/*
 * VERSION 14 - the optimal solver in C, with every idea from V2-V12.
 *
 *   IDA* (V5) on numbers and move tables (V4)
 *   corner table + 7-edge table (V12), both packed 4 bits per entry (V10)
 *   K rotated copies of the 7-edge lookup (V6, V7)
 *   lookups on the inverse position too (V11): corners, 7 edges, and 7 edges of
 *     the x2 copy, read from the full piece lists that each node carries
 *   the 6-move sequence table instead of hand-written rules (V9)
 *   one thread per core sharing out 2-move jobs (V8)
 *
 * Usage: ida_final <tables dir> <threads> <use_inverse> <machine states>
 *        <cp> <co> <K> (<e7> <conj x12>) x K  <cp x8> <co x8> <ep x12> <eo x12>
 * Prints the solution (move numbers 2*face + dir), then the positions visited.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <stdatomic.h>

#define MAXK 24
#define MAXD 40

static int32_t *cp_move, *co_move, *pos7, *machine;
static uint8_t *flip7, *pdb_c, *pdb_e7;
static int K, use_inv;
static int conj[MAXK][12];
static int8_t mc_cp[12][8], mc_co[12][8], mc_ep[12][12], mc_eo[12][12];   /* moves as piece lists */
static int S[12];                                                       /* x2 rotation, edge slots */

typedef struct { int32_t cp, co, e[MAXK]; int8_t xcp[8], xco[8], xep[12], xeo[12]; } State;

static void *load(const char *dir, const char *name, size_t bytes) {
    char p[512]; snprintf(p, sizeof p, "%s/%s", dir, name);
    FILE *f = fopen(p, "rb"); if (!f) { perror(p); exit(1); }
    void *m = malloc(bytes);
    if (fread(m, 1, bytes, f) != bytes) { fprintf(stderr, "short read %s\n", p); exit(1); }
    fclose(f); return m;
}

static inline int get4(const uint8_t *t, int64_t i) {          /* V10: two entries per byte */
    uint8_t b = t[i >> 1];
    return (i & 1) ? (b >> 4) : (b & 15);
}

static int rank8(const int8_t *p) {                            /* permutation of 8 -> 0..40319 */
    static const int f[8] = {5040, 720, 120, 24, 6, 2, 1, 1};
    int r = 0;
    for (int i = 0; i < 8; i++) {
        int c = 0;
        for (int j = i + 1; j < 8; j++) c += p[j] < p[i];
        r += c * f[i];
    }
    return r;
}

static int64_t rank7(const int8_t *p) {                        /* 7 ordered slots of 12 */
    static const int mult[7] = {11*10*9*8*7*6, 10*9*8*7*6, 9*8*7*6, 8*7*6, 7*6, 6, 1};
    int64_t r = 0;
    for (int j = 0; j < 7; j++) {
        int below = p[j];
        for (int i = 0; i < j; i++) below -= p[i] < p[j];
        r += (int64_t)below * mult[j];
    }
    return r;
}

static inline int heuristic(const State *s, int limit) {
    int h = get4(pdb_c, (int64_t)s->cp * 2187 + s->co);
    for (int i = 0; i < K && h <= limit; i++) {
        int x = get4(pdb_e7, s->e[i]);
        if (x > h) h = x;
    }
    if (!use_inv || h > limit) return h;                       /* already cut: skip the inverse */
    /* V11: the inverse Y. Piece p in slot s (X)  <=>  piece s in slot p (Y). */
    int8_t inv[8], p7[7];
    for (int j = 0; j < 8; j++) inv[s->xcp[j]] = j;
    int co = 0;
    for (int i = 6; i >= 0; i--) co = co * 3 + (3 - s->xco[inv[i]]) % 3;
    int x = get4(pdb_c, (int64_t)rank8(inv) * 2187 + co);
    if (x > h) h = x;
    if (h > limit) return h;
    int fl = 0;
    for (int a = 0; a < 7; a++) { p7[a] = s->xep[a]; fl |= s->xeo[a] << a; }
    x = get4(pdb_e7, rank7(p7) * 128 + fl);
    if (x > h) h = x;
    if (h > limit) return h;
    fl = 0;
    for (int a = 0; a < 7; a++) { p7[a] = S[s->xep[S[a]]]; fl |= s->xeo[S[a]] << a; }
    x = get4(pdb_e7, rank7(p7) * 128 + fl);
    if (x > h) h = x;
    return h;
}

static inline void step(const State *s, int m, State *o) {
    o->cp = cp_move[s->cp * 12 + m];
    o->co = co_move[s->co * 12 + m];
    for (int i = 0; i < K; i++) {
        int e = s->e[i], mm = conj[i][m], p = e >> 7;
        o->e[i] = pos7[p * 12 + mm] * 128 + ((e & 127) ^ flip7[p * 12 + mm]);
    }
    if (use_inv) {
        for (int i = 0; i < 8; i++) {
            o->xcp[i] = s->xcp[mc_cp[m][i]];
            o->xco[i] = (s->xco[mc_cp[m][i]] + mc_co[m][i]) % 3;
        }
        for (int i = 0; i < 12; i++) {
            o->xep[i] = s->xep[mc_ep[m][i]];
            o->xeo[i] = s->xeo[mc_ep[m][i]] ^ mc_eo[m][i];
        }
    }
}

/* ---------------------------------------------------------------- IDA* */
static atomic_int found;
static int solution[MAXD], solution_len;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
typedef struct { long long nodes; int len; int path[MAXD]; } Worker;

static int search(Worker *w, const State *s, int g, int bound, int ms) {
    w->nodes++;
    int h = heuristic(s, bound - g);
    if (g + h > bound) return g + h;
    if (h == 0) { w->len = g; return -1; }
    if (atomic_load_explicit(&found, memory_order_relaxed)) return 999;
    int smallest = 999;
    State t;
    for (int m = 0; m < 12; m++) {
        int nm = machine[ms * 12 + m];                       /* V9 */
        if (nm < 0) continue;
        w->path[g] = m;
        step(s, m, &t);
        int r = search(w, &t, g + 1, bound, nm);
        if (r == -1) return -1;
        if (r < smallest) smallest = r;
    }
    return smallest;
}

static State jobs[144];
static int job_m[144][2], job_ms[144], njobs, bound, next_bound;
static atomic_int next_job;

static void *worker(void *arg) {
    Worker *w = arg; int j;
    while ((j = atomic_fetch_add(&next_job, 1)) < njobs && !atomic_load(&found)) {
        w->path[0] = job_m[j][0]; w->path[1] = job_m[j][1];
        int r = search(w, &jobs[j], 2, bound, job_ms[j]);
        pthread_mutex_lock(&lock);
        if (r == -1 && !found) { found = 1; solution_len = w->len; memcpy(solution, w->path, sizeof(int) * w->len); }
        else if (r != -1 && r < next_bound) next_bound = r;
        pthread_mutex_unlock(&lock);
    }
    return NULL;
}

int main(int argc, char **argv) {
    const char *dir = argv[1];
    int threads = atoi(argv[2]), a = 5;
    use_inv = atoi(argv[3]);
    int nstates = atoi(argv[4]);
    State st; memset(&st, 0, sizeof st);
    st.cp = atoi(argv[a++]); st.co = atoi(argv[a++]); K = atoi(argv[a++]);
    for (int i = 0; i < K; i++) {
        st.e[i] = atoi(argv[a++]);
        for (int m = 0; m < 12; m++) conj[i][m] = atoi(argv[a++]);
    }
    for (int i = 0; i < 8; i++) st.xcp[i] = atoi(argv[a++]);
    for (int i = 0; i < 8; i++) st.xco[i] = atoi(argv[a++]);
    for (int i = 0; i < 12; i++) st.xep[i] = atoi(argv[a++]);
    for (int i = 0; i < 12; i++) st.xeo[i] = atoi(argv[a++]);

    machine = load(dir, "sequence_machine.raw", (size_t)nstates * 48);
    cp_move = load(dir, "cp_move.raw", 40320 * 48);
    co_move = load(dir, "co_move.raw", 2187 * 48);
    pos7 = load(dir, "pos7.raw", (size_t)3991680 * 48);
    flip7 = load(dir, "flip7.raw", (size_t)3991680 * 12);
    pdb_c = load(dir, "pdb_corners_3x3.p4", 88179840 / 2);
    pdb_e7 = load(dir, "pdb_edges7.p4", 510935040 / 2);
    int8_t *mc = load(dir, "move_cubies.raw", 12 * 40);
    for (int m = 0; m < 12; m++) {
        memcpy(mc_cp[m], mc + m * 40, 8); memcpy(mc_co[m], mc + m * 40 + 8, 8);
        memcpy(mc_ep[m], mc + m * 40 + 16, 12); memcpy(mc_eo[m], mc + m * 40 + 28, 12);
    }
    int8_t *s2 = load(dir, "x2_slots.raw", 12);
    for (int i = 0; i < 12; i++) S[i] = s2[i];

    /* 30 Dec 2026: optional last two arguments, first and last budget to try, in steps of 2. Every quarter turn
     * swaps corners an odd number of times, so all solutions of a cube are of even length or all of odd length. If no
     * solution of up to `last` moves exists, the program prints "none". Without them it works as before. */
    int step2 = argc > a + 1, first = step2 ? atoi(argv[a]) : 0, last = step2 ? atoi(argv[a + 1]) : 99;

    Worker w0; memset(&w0, 0, sizeof w0);
    long long total = 0;
    for (bound = step2 ? 3 : heuristic(&st, 99); bound < 3; bound++) {
        int r = search(&w0, &st, 0, bound, 0);
        if (r == -1) {
            for (int i = 0; i < w0.len; i++) printf("%d ", w0.path[i]);
            printf("\n%lld\n", w0.nodes); return 0;
        }
    }
    total += w0.nodes;
    for (int m1 = 0; m1 < 12; m1++)
        for (int m2 = 0; m2 < 12; m2++) {
            int s1 = machine[m1];
            if (s1 < 0 || machine[s1 * 12 + m2] < 0) continue;
            State t; step(&st, m1, &t); step(&t, m2, &jobs[njobs]);
            job_m[njobs][0] = m1; job_m[njobs][1] = m2; job_ms[njobs] = machine[s1 * 12 + m2];
            njobs++;
        }
    Worker *ws = calloc(threads, sizeof(Worker));
    pthread_t *tid = malloc(sizeof(pthread_t) * threads);
    if (bound < 3) bound = 3;
    if (step2) bound = first;
    for (;;) {
        atomic_store(&next_job, 0); next_bound = 999;
        for (int i = 0; i < threads; i++) pthread_create(&tid[i], NULL, worker, &ws[i]);
        for (int i = 0; i < threads; i++) pthread_join(tid[i], NULL);
        if (found) break;
        bound = step2 ? bound + 2 : next_bound;
        if (step2 && bound > last) break;
    }
    for (int i = 0; i < threads; i++) total += ws[i].nodes;
    if (!found) printf("none");
    for (int i = 0; i < solution_len; i++) printf("%d ", solution[i]);
    printf("\n%lld\n", total);
    return 0;
}

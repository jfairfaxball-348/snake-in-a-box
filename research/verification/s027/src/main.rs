// Exact local search tools for snakes and coils in Q_n.
// All searches are exhaustive depth-first searches with admissible bounds;
// a run that hits its node limit reports "INCOMPLETE" and proves nothing.
mod half;
mod beam;
use half::{Half, apply, CoilD};
use std::env;
use std::fs;

#[derive(Clone)]
struct Ctx {
    n: usize,
    in_o: Vec<bool>,
    cnt_o: Vec<u8>,
    in_p: Vec<bool>,
    cnt_p: Vec<u8>,
    path: Vec<u32>,
    nodes: u64,
    limit: u64,
    aborted: bool,
    // BFS scratch
    mark: Vec<u32>,
    stamp: u32,
    queue: Vec<u32>,
}

impl Ctx {
    fn new(n: usize, obstacles: &[u32], limit: u64) -> Ctx {
        let nv = 1usize << n;
        let mut c = Ctx {
            n,
            in_o: vec![false; nv],
            cnt_o: vec![0; nv],
            in_p: vec![false; nv],
            cnt_p: vec![0; nv],
            path: Vec::new(),
            nodes: 0,
            limit,
            aborted: false,
            mark: vec![0; nv],
            stamp: 0,
            queue: Vec::with_capacity(nv),
        };
        for &v in obstacles {
            c.add_o(v);
        }
        c
    }
    fn add_o(&mut self, v: u32) {
        self.in_o[v as usize] = true;
        for b in 0..self.n {
            self.cnt_o[(v ^ (1 << b)) as usize] += 1;
        }
    }
    fn push(&mut self, v: u32) {
        self.in_p[v as usize] = true;
        for b in 0..self.n {
            self.cnt_p[(v ^ (1 << b)) as usize] += 1;
        }
        self.path.push(v);
    }
    fn pop(&mut self) {
        let v = self.path.pop().unwrap();
        self.in_p[v as usize] = false;
        for b in 0..self.n {
            self.cnt_p[(v ^ (1 << b)) as usize] -= 1;
        }
    }
    // Is y a legal next vertex when growing from `end`?
    // start = the fixed attachment vertex (in O). When path empty, y must have cnt_o==1 (only start).
    #[inline]
    fn legal_next(&self, y: u32) -> bool {
        let yu = y as usize;
        if self.in_o[yu] || self.in_p[yu] {
            return false;
        }
        if self.path.is_empty() {
            self.cnt_o[yu] == 1 && self.cnt_p[yu] == 0
        } else {
            self.cnt_o[yu] == 0 && self.cnt_p[yu] == 1
        }
    }
    // Upper bound on number of further vertices that can be appended from `end`.
    fn bound(&mut self, end: u32) -> usize {
        self.stamp += 1;
        let st = self.stamp;
        self.queue.clear();
        let mut cnt = [0usize; 2];
        for b in 0..self.n {
            let y = end ^ (1 << b);
            if self.legal_next(y) {
                self.mark[y as usize] = st;
                self.queue.push(y);
            }
        }
        let mut qi = 0;
        while qi < self.queue.len() {
            let x = self.queue[qi];
            qi += 1;
            cnt[(x.count_ones() & 1) as usize] += 1;
            for b in 0..self.n {
                let y = x ^ (1 << b);
                let yu = y as usize;
                if self.mark[yu] == st || self.in_o[yu] || self.in_p[yu] {
                    continue;
                }
                if self.cnt_o[yu] != 0 || self.cnt_p[yu] != 0 {
                    continue;
                }
                self.mark[yu] = st;
                self.queue.push(y);
            }
        }
        let p = ((end.count_ones() + 1) & 1) as usize;
        let (cp, cq) = (cnt[p], cnt[1 - p]);
        if cp == 0 {
            0
        } else if cp > cq {
            2 * cq + 1
        } else {
            2 * cp
        }
    }
}

// Exhaustive maximum free-end growth from `start` (which must be in O).
// Returns (best length, best path). Stops early once `stop_at` reached.
fn grow_free(c: &mut Ctx, start: u32, stop_at: usize, best: &mut usize, bestp: &mut Vec<u32>) {
    let end = if c.path.is_empty() { start } else { *c.path.last().unwrap() };
    let len = c.path.len();
    if len > *best {
        *best = len;
        *bestp = c.path.clone();
    }
    if *best >= stop_at || c.aborted {
        return;
    }
    c.nodes += 1;
    if c.nodes > c.limit {
        c.aborted = true;
        return;
    }
    let bd = c.bound(end);
    if len + bd <= *best {
        return;
    }
    for b in 0..c.n {
        let y = end ^ (1 << b);
        if c.legal_next(y) {
            c.push(y);
            grow_free(c, start, stop_at, best, bestp);
            c.pop();
            if *best >= stop_at || c.aborted {
                return;
            }
        }
    }
}

// Exhaustive maximum interior replacement between e1 and e2 (both in O, nonadjacent).
fn grow_bridge(c: &mut Ctx, e1: u32, e2: u32, stop_at: usize, best: &mut i64, bestp: &mut Vec<u32>) {
    let end = if c.path.is_empty() { e1 } else { *c.path.last().unwrap() };
    let len = c.path.len();
    if c.aborted {
        return;
    }
    c.nodes += 1;
    if c.nodes > c.limit {
        c.aborted = true;
        return;
    }
    // terminal completions: y adjacent to end and to e2, legal as last vertex
    for b in 0..c.n {
        let y = end ^ (1 << b);
        let yu = y as usize;
        if c.in_o[yu] || c.in_p[yu] {
            continue;
        }
        let adj_e2 = (y ^ e2).count_ones() == 1;
        if !adj_e2 {
            continue;
        }
        let ok = if c.path.is_empty() {
            c.cnt_o[yu] == 2 && c.cnt_p[yu] == 0
        } else {
            c.cnt_o[yu] == 1 && c.cnt_p[yu] == 1
        };
        if ok && (len as i64 + 1) > *best {
            *best = len as i64 + 1;
            let mut p = c.path.clone();
            p.push(y);
            *bestp = p;
            if *best as usize >= stop_at {
                return;
            }
        }
    }
    // bound: further interior vertices plus final
    let bd = c.bound(end) + 1;
    if (len + bd) as i64 <= *best {
        return;
    }
    for b in 0..c.n {
        let y = end ^ (1 << b);
        if c.legal_next(y) {
            c.push(y);
            grow_bridge(c, e1, e2, stop_at, best, bestp);
            c.pop();
            if *best >= stop_at as i64 || c.aborted {
                return;
            }
        }
    }
}

// Two free ends e1, e2 (both in O). Maximise g1+g2. Returns best total and paths.
fn grow_two(
    c: &mut Ctx,
    e1: u32,
    e2: u32,
    m2_unc: usize,
    stop_at: usize,
    best: &mut usize,
    best1: &mut Vec<u32>,
    best2: &mut Vec<u32>,
    inner_limit: u64,
) {
    if c.aborted {
        return;
    }
    let end = if c.path.is_empty() { e1 } else { *c.path.last().unwrap() };
    let len1 = c.path.len();
    c.nodes += 1;
    if c.nodes > c.limit {
        c.aborted = true;
        return;
    }
    let bd = c.bound(end);
    if len1 + bd + m2_unc <= *best {
        return;
    }
    // evaluate end2 given current path1
    let mut obs: Vec<u32> = Vec::new();
    for v in 0..(1u32 << c.n) {
        if c.in_o[v as usize] {
            obs.push(v);
        }
    }
    obs.extend_from_slice(&c.path);
    let mut c2 = Ctx::new(c.n, &obs, inner_limit);
    let mut b2 = 0usize;
    let mut p2 = Vec::new();
    let need2 = if *best + 1 > len1 { *best + 1 - len1 } else { 0 };
    let _ = need2;
    grow_free(&mut c2, e2, usize::MAX, &mut b2, &mut p2);
    if c2.aborted {
        c.aborted = true;
        return;
    }
    let m2_here = b2;
    if len1 + m2_here > *best {
        *best = len1 + m2_here;
        *best1 = c.path.clone();
        *best2 = p2;
        if *best >= stop_at {
            return;
        }
    }
    if len1 + bd + m2_here <= *best {
        return;
    }
    for b in 0..c.n {
        let y = end ^ (1 << b);
        if c.legal_next(y) {
            c.push(y);
            grow_two(c, e1, e2, m2_here, stop_at, best, best1, best2, inner_limit);
            c.pop();
            if *best >= stop_at || c.aborted {
                return;
            }
        }
    }
}

fn enum_bridge(c: &mut Ctx, e1: u32, e2: u32, k: usize, out: &mut Vec<Vec<u32>>, cap: usize) {
    if out.len() >= cap || c.aborted { return; }
    c.nodes += 1;
    if c.nodes > c.limit { c.aborted = true; return; }
    let end = if c.path.is_empty() { e1 } else { *c.path.last().unwrap() };
    let len = c.path.len();
    if len + 1 == k {
        for b in 0..c.n {
            let y = end ^ (1 << b); let yu = y as usize;
            if c.in_o[yu] || c.in_p[yu] || (y ^ e2).count_ones() != 1 { continue; }
            let ok = if c.path.is_empty() { c.cnt_o[yu] == 2 && c.cnt_p[yu] == 0 } else { c.cnt_o[yu] == 1 && c.cnt_p[yu] == 1 };
            if ok { let mut p = c.path.clone(); p.push(y); out.push(p); }
        }
        return;
    }
    // parity/region bound
    if len + c.bound(end) + 1 < k { return; }
    for b in 0..c.n {
        let y = end ^ (1 << b);
        if c.legal_next(y) { c.push(y); enum_bridge(c, e1, e2, k, out, cap); c.pop(); }
    }
}

fn parse_seq(s: &str) -> Vec<usize> {
    let s = s.trim();
    if s.contains(' ') || s.contains(',') {
        s.split(|ch: char| ch == ' ' || ch == ',' || ch == '\n')
            .filter(|t| !t.is_empty())
            .map(|t| t.parse().unwrap())
            .collect()
    } else {
        s.chars()
            .filter(|ch| ch.is_ascii_alphanumeric())
            .map(|ch| ch.to_digit(36).unwrap() as usize)
            .collect()
    }
}

fn verts(t: &[usize]) -> Vec<u32> {
    let mut v = vec![0u32];
    for &a in t {
        let x = *v.last().unwrap() ^ (1u32 << a);
        v.push(x);
    }
    v
}

fn check_snake(v: &[u32], n: usize) -> bool {
    let nv = 1usize << n;
    let mut idx = vec![usize::MAX; nv];
    for (i, &x) in v.iter().enumerate() {
        if idx[x as usize] != usize::MAX {
            return false;
        }
        idx[x as usize] = i;
    }
    for (i, &x) in v.iter().enumerate() {
        for b in 0..n {
            let j = idx[(x ^ (1 << b)) as usize];
            if j != usize::MAX && (j as i64 - i as i64).abs() != 1 {
                return false;
            }
        }
    }
    true
}

fn check_coil(v: &[u32], n: usize) -> bool {
    // v: cyclic list of distinct vertices, v[last] adjacent to v[0]
    let m = v.len();
    let nv = 1usize << n;
    let mut idx = vec![usize::MAX; nv];
    for (i, &x) in v.iter().enumerate() {
        if idx[x as usize] != usize::MAX {
            return false;
        }
        idx[x as usize] = i;
    }
    for (i, &x) in v.iter().enumerate() {
        let mut deg = 0;
        for b in 0..n {
            let j = idx[(x ^ (1 << b)) as usize];
            if j != usize::MAX {
                let d = (j + m - i) % m;
                if d != 1 && d != m - 1 {
                    return false;
                }
                deg += 1;
            }
        }
        if deg != 2 {
            return false;
        }
    }
    true
}

fn to_trans(v: &[u32]) -> String {
    let mut s = String::new();
    for w in v.windows(2) {
        let d = (w[0] ^ w[1]).trailing_zeros();
        s.push(std::char::from_digit(d, 36).unwrap());
    }
    s
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let cmd = args[1].as_str();
    let text = fs::read_to_string(&args[2]).unwrap();
    let t = parse_seq(&text);
    let n = *t.iter().max().unwrap() + 1;
    let n = if args.len() > 5 { args[5].parse().unwrap() } else { n };
    match cmd {
        "verify" => {
            let v = verts(&t);
            if *v.last().unwrap() == 0 {
                let c = &v[..v.len() - 1];
                println!("coil len {} n {} valid {}", c.len(), n, check_coil(c, n));
            } else {
                println!("snake edges {} n {} valid {}", t.len(), n, check_snake(&v, n));
            }
        }
        // interior window replacement: windows with 1..=W interior vertices
        "bridge" => {
            let w: usize = args[3].parse().unwrap();
            let limit: u64 = args[4].parse().unwrap();
            let v = verts(&t);
            assert!(check_snake(&v, n));
            let l = v.len() - 1;
            let mut incomplete = 0;
            let mut total_nodes = 0u64;
            let mut maxgain = i64::MIN;
            for i in 0..l {
                for k in 1..=w {
                    let j = i + k + 1;
                    if j > l {
                        break;
                    }
                    let mut obs: Vec<u32> = v[..=i].to_vec();
                    obs.extend_from_slice(&v[j..]);
                    let mut c = Ctx::new(n, &obs, limit);
                    let mut best: i64 = -1;
                    let mut bp = Vec::new();
                    grow_bridge(&mut c, v[i], v[j], k + 2, &mut best, &mut bp);
                    total_nodes += c.nodes;
                    if c.aborted {
                        incomplete += 1;
                        println!("INCOMPLETE window i={} k={}", i, k);
                        continue;
                    }
                    let gain = best - k as i64;
                    if gain > maxgain {
                        maxgain = gain;
                    }
                    if gain > 0 {
                        let mut nv: Vec<u32> = v[..=i].to_vec();
                        nv.extend_from_slice(&bp);
                        nv.extend_from_slice(&v[j..]);
                        println!(
                            "IMPROVEMENT window i={} k={} new={} -> edges {} valid {} seq {}",
                            i,
                            k,
                            best,
                            nv.len() - 1,
                            check_snake(&nv, n),
                            to_trans(&nv)
                        );
                    }
                }
            }
            println!("bridge W={} maxgain {} incomplete {} nodes {}", w, maxgain, incomplete, total_nodes);
        }
        // end regrowth: retract a from start and b from end with a+b<=W, regrow both exactly
        "ends" => {
            let w: usize = args[3].parse().unwrap();
            let limit: u64 = args[4].parse().unwrap();
            let v = verts(&t);
            assert!(check_snake(&v, n));
            let l = v.len() - 1;
            let mut incomplete = 0;
            let mut best_gain = i64::MIN;
            for a in 0..=w {
                for b in 0..=(w - a) {
                    if a + b + 2 > l {
                        continue;
                    }
                    let core = &v[a..=(l - b)];
                    let e1 = core[0];
                    let e2 = *core.last().unwrap();
                    // unconstrained max for end2
                    let mut c2 = Ctx::new(n, core, limit);
                    let mut m2 = 0;
                    let mut p2 = Vec::new();
                    grow_free(&mut c2, e2, usize::MAX, &mut m2, &mut p2);
                    if c2.aborted {
                        incomplete += 1;
                        println!("INCOMPLETE a={} b={} (end2 alone)", a, b);
                        continue;
                    }
                    let mut c = Ctx::new(n, core, limit);
                    let mut best = 0usize;
                    let mut b1 = Vec::new();
                    let mut b2v = Vec::new();
                    grow_two(&mut c, e1, e2, m2, a + b + 1, &mut best, &mut b1, &mut b2v, limit);
                    if c.aborted {
                        incomplete += 1;
                        println!("INCOMPLETE a={} b={}", a, b);
                        continue;
                    }
                    let gain = best as i64 - (a + b) as i64;
                    if gain > best_gain {
                        best_gain = gain;
                    }
                    if gain > 0 {
                        let mut nv: Vec<u32> = b1.iter().rev().cloned().collect();
                        nv.extend_from_slice(core);
                        nv.extend_from_slice(&b2v);
                        println!(
                            "IMPROVEMENT a={} b={} -> edges {} valid {} seq {}",
                            a,
                            b,
                            nv.len() - 1,
                            check_snake(&nv, n),
                            to_trans(&nv)
                        );
                    }
                }
            }
            println!("ends W={} best_gain {} incomplete {}", w, best_gain, incomplete);
        }
        // coil: remove a cyclic window of w vertices (1..=W), regrow both ends
        "coilcut" => {
            let w: usize = args[3].parse().unwrap();
            let limit: u64 = args[4].parse().unwrap();
            let v = verts(&t);
            assert_eq!(*v.last().unwrap(), 0);
            let cyc: Vec<u32> = v[..v.len() - 1].to_vec();
            assert!(check_coil(&cyc, n));
            let m = cyc.len();
            let step: usize = if args.len() > 6 { args[6].parse().unwrap() } else { 1 };
            let mut best_snake = 0usize;
            let mut incomplete = 0;
            let mut s = 0;
            while s < m {
                for k in 1..=w {
                    // remove cyc[s..s+k) cyclic; path = cyc[s+k], ..., cyc[s-1]
                    let mut core = Vec::with_capacity(m - k);
                    for i in 0..(m - k) {
                        core.push(cyc[(s + k + i) % m]);
                    }
                    let e1 = core[0];
                    let e2 = *core.last().unwrap();
                    let mut c2 = Ctx::new(n, &core, limit);
                    let mut m2 = 0;
                    let mut p2 = Vec::new();
                    grow_free(&mut c2, e2, usize::MAX, &mut m2, &mut p2);
                    if c2.aborted {
                        incomplete += 1;
                        continue;
                    }
                    let mut c = Ctx::new(n, &core, limit);
                    let mut best = 0usize;
                    let mut b1 = Vec::new();
                    let mut b2v = Vec::new();
                    grow_two(&mut c, e1, e2, m2, usize::MAX, &mut best, &mut b1, &mut b2v, limit);
                    if c.aborted {
                        incomplete += 1;
                        println!("INCOMPLETE s={} k={}", s, k);
                        continue;
                    }
                    let edges = core.len() + best - 1;
                    if edges > best_snake {
                        best_snake = edges;
                        let mut nv: Vec<u32> = b1.iter().rev().cloned().collect();
                        nv.extend_from_slice(&core);
                        nv.extend_from_slice(&b2v);
                        println!(
                            "best so far s={} k={} edges {} valid {} seq {}",
                            s,
                            k,
                            nv.len() - 1,
                            check_snake(&nv, n),
                            to_trans(&nv)
                        );
                    }
                }
                s += step;
            }
            println!("coilcut W={} best snake edges {} incomplete {}", w, best_snake, incomplete);
        }

        "close" => {
            // snake -> coil: retract a from start, b from end (a+b<=W), bridge the two new ends exactly
            let w: usize = args[3].parse().unwrap();
            let limit: u64 = args[4].parse().unwrap();
            let v = verts(&t);
            assert!(check_snake(&v, n));
            let l = v.len() - 1;
            let mut bestc = 0usize;
            for a in 0..=w { for b in 0..=(w - a) {
                if a + b + 4 > l { continue; }
                let core = &v[a..=(l - b)];
                let e1 = *core.last().unwrap(); let e2 = core[0];
                if (e1 ^ e2).count_ones() == 1 { continue; }
                let mut c = Ctx::new(n, core, limit);
                let mut best: i64 = -1; let mut bp = Vec::new();
                grow_bridge(&mut c, e1, e2, usize::MAX, &mut best, &mut bp);
                if best < 1 { continue; }
                let mut cyc: Vec<u32> = core.to_vec(); cyc.extend_from_slice(&bp);
                assert!(check_coil(&cyc, n));
                if cyc.len() > bestc { bestc = cyc.len(); let mut cc = cyc.clone(); cc.push(cyc[0]); let base = cc[0]; let cc: Vec<u32> = cc.iter().map(|&x| x ^ base).collect(); println!("a={} b={} coil {} aborted {} seq {}", a, b, cyc.len(), c.aborted, to_trans(&cc)); }
            }}
            println!("close W={} best coil {}", w, bestc);
        }
        "plateau" => {
            // coil: all equal-length window replacements (windows of 1..=W interior vertices);
            // writes each new coil's transition sequence to stdout lines "COIL <seq>"
            let w: usize = args[3].parse().unwrap();
            let limit: u64 = args[4].parse().unwrap();
            let v = verts(&t);
            assert_eq!(*v.last().unwrap(), 0);
            let cyc: Vec<u32> = v[..v.len() - 1].to_vec();
            assert!(check_coil(&cyc, n));
            let m = cyc.len();
            let mut seen = std::collections::HashSet::new();
            let mut count = 0;
            for s0 in 0..m {
                for k in 1..=w {
                    // window interior cyc[s0+1 .. s0+k], endpoints cyc[s0], cyc[s0+k+1]
                    let e1 = cyc[s0]; let e2 = cyc[(s0 + k + 1) % m];
                    let mut obs = vec![];
                    for i in 0..(m - k) { obs.push(cyc[(s0 + k + 1 + i) % m]); }
                    let mut c = Ctx::new(n, &obs, limit);
                    let mut out = vec![];
                    enum_bridge(&mut c, e1, e2, k, &mut out, 100000);
                    let orig: Vec<u32> = (1..=k).map(|i| cyc[(s0 + i) % m]).collect();
                    for p in out {
                        if p == orig { continue; }
                        let mut nc = vec![e1]; nc.extend_from_slice(&p);
                        for i in 0..(m - k - 1) { nc.push(cyc[(s0 + k + 1 + i) % m]); }
                        assert!(check_coil(&nc, n));
                        let mut key = nc.clone(); key.sort();
                        if seen.insert(key) { count += 1; let mut cc = nc.clone(); cc.push(nc[0]);
                            // normalise to start at 0
                            let base = cc[0]; let cc: Vec<u32> = cc.iter().map(|&x| x ^ base).collect();
                            println!("COIL {} {} {}", s0, k, to_trans(&cc)); }
                    }
                }
            }
            println!("plateau W={} new coils {}", w, count);
        }
        "alt" => {
            // alternating half re-optimisation for a Q_{n} snake with a coordinate used once.
            // args: file rounds width
            let rounds: usize = args[3].parse().unwrap();
            let width: usize = args[4].parse().unwrap();
            let v = verts(&t);
            assert!(check_snake(&v, n));
            let a = (0..n).find(|&a| t.iter().filter(|&&x| x == a).count() == 1).expect("no coordinate used once");
            let p = t.iter().position(|&x| x == a).unwrap();
            let m = n - 1;
            let drop = |x: u32| -> u32 { let lo = x & ((1u32 << a) - 1); let hi = x >> (a + 1); lo | (hi << a) };
            let mut f: Vec<u32> = v[..=p].iter().rev().map(|&x| drop(x)).collect(); // starts at x0
            let mut g: Vec<u32> = v[p + 1..].iter().map(|&x| drop(x)).collect();     // starts at x0
            let x0 = f[0];
            assert_eq!(g[0], x0);
            let mut best = f.len() + g.len();
            println!("start |F|={} |G|={} total vertices {}", f.len(), g.len(), best);
            for r in 0..rounds {
                // rebuild g avoiding f
                let g2 = beam::beam(m, &f[1..], x0, width, 1);
                if g2.len() >= g.len() { g = g2; }
                let f2 = beam::beam(m, &g[1..], x0, width, 1);
                if f2.len() >= f.len() { f = f2; }
                let tot = f.len() + g.len();
                // assemble Q_n snake (coordinate m as crossing)
                let mut s: Vec<u32> = f.iter().rev().cloned().collect();
                for &y in g.iter() { s.push(y | (1u32 << m)); }
                let ok = check_snake(&s, n);
                println!("round {} |F|={} |G|={} edges {} valid {}", r, f.len(), g.len(), s.len() - 1, ok);
                if tot > best { best = tot; println!("IMPROVED seq {}", to_trans(&s)); }
            }
        }
        "open2" => {
            // c=2 opening: Q_n snake/coil; coordinate a used exactly twice; keep the half containing the
            // middle segment fixed (G), rebuild the other half as two paths from the two crossing points.
            // args: file width L1min L1max step
            let width: usize = args[3].parse().unwrap();
            let l1min: usize = args[4].parse().unwrap();
            let l1max: usize = args[5].parse().unwrap();
            let step: usize = args[6].parse().unwrap();
            let v0 = verts(&t);
            let is_coil = *v0.last().unwrap() == 0;
            let v: Vec<u32> = if is_coil { v0[..v0.len()-1].to_vec() } else { v0.clone() };
            let nn = *t.iter().max().unwrap() + 1;
            let a = (0..nn).filter(|&a| t.iter().filter(|&&x| x == a).count() == 2).last().expect("no coordinate used twice");
            let pos: Vec<usize> = t.iter().enumerate().filter(|(_, &x)| x == a).map(|(i, _)| i).collect();
            let m = nn - 1;
            let drop = |x: u32| -> u32 { let lo = x & ((1u32 << a) - 1); let hi = x >> (a + 1); lo | (hi << a) };
            // middle segment = v[pos0+1 ..= pos1]
            let gseg: Vec<u32> = v[pos[0] + 1..=pos[1]].iter().map(|&x| drop(x)).collect();
            let r1 = gseg[0]; let r2 = *gseg.last().unwrap();
            let orig_other = v.len() - gseg.len();
            println!("coord {} used at {:?}; |G|={} other half currently {} (coil {})", a, pos, gseg.len(), orig_other, is_coil);
            let mut best = 0;
            let mut l1 = l1min;
            while l1 <= l1max {
                let mut forb: Vec<u32> = gseg[1..gseg.len()-1].to_vec();
                forb.push(r2); for b in 0..m { forb.push(r2 ^ (1 << b)); }
                let p1 = beam::beam_cap(m, &forb, r1, width, 1, l1);
                let mut forb2: Vec<u32> = gseg[1..gseg.len()-1].to_vec();
                for &x in p1.iter() { forb2.push(x); for b in 0..m { forb2.push(x ^ (1 << b)); } }
                let p2 = beam::beam(m, &forb2, r2, width, 1);
                let tot = p1.len() + p2.len();
                // assemble: reverse(p1) in half0, G in half1 (from r1 to r2), p2 in half0
                let mut s: Vec<u32> = p1.iter().rev().cloned().collect();
                for &y in gseg.iter() { s.push(y | (1u32 << m)); }
                s.extend_from_slice(&p2);
                let ok = check_snake(&s, nn);
                if tot > best { best = tot; }
                println!("L1={} |P1|={} |P2|={} other={} -> edges {} valid {}{}", l1, p1.len(), p2.len(), tot, s.len() - 1, ok, if s.len() - 1 >= 192 { format!(" RECORD seq {}", to_trans(&s)) } else { String::new() });
                l1 += step;
            }
            println!("open2 best other-half {} -> edges {}", best, best + gseg.len() - 1);
        }
        "beamc" => {
            // c=1 half completion by beam search: args file which width alpha [n]
            let which: usize = args[3].parse().unwrap();
            let width: usize = args[4].parse().unwrap();
            let alpha: i64 = if args.len() > 6 { args[6].parse().unwrap() } else { 1 };
            let v = verts(&t);
            assert!(check_snake(&v, n));
            let fv: Vec<u32> = if which == 0 { v.iter().rev().cloned().collect() } else { v.clone() };
            let x0 = *fv.last().unwrap();
            let forb: Vec<u32> = fv[..fv.len() - 1].to_vec();
            let g = beam::beam(n, &forb, x0, width, alpha);
            let mut s: Vec<u32> = fv.clone();
            for &y in g.iter().skip(1) { s.push(y | (1u32 << n)); }
            // note x0 appears in both halves: F ends at x0 (layer0), G starts at x0 (layer1)
            let mut s2: Vec<u32> = fv.clone(); s2.push(x0 | (1u32 << n)); for &y in g.iter().skip(1) { s2.push(y | (1u32 << n)); }
            println!("beamc which={} width={} |F|={} |G|={} -> Q{} snake edges {} valid {}", which, width, fv.len(), g.len(), n + 1, s2.len() - 1, check_snake(&s2, n + 1));
            println!("seq {}", to_trans(&s2));
            let _ = s;
        }
        "complete" => {
            // c=1 completion: F given; grow longest G from an endpoint avoiding F's vertices.
            let which: usize = args[3].parse().unwrap();
            let limit: u64 = args[4].parse().unwrap();
            let v = verts(&t);
            assert!(check_snake(&v, n));
            let fv: Vec<u32> = if which == 0 { v.iter().rev().cloned().collect() } else { v.clone() };
            let x0 = *fv.last().unwrap();
            let forb: Vec<u32> = fv[..fv.len() - 1].to_vec();
            let mut h = Half::new(n, &forb, limit);
            h.push(x0);
            h.dfs(usize::MAX);
            let g = h.bestp.clone();
            // build Q_{n+1} snake: F (ending at x0) in half 0, then G in half 1
            let mut s: Vec<u32> = fv.clone();
            for &y in g.iter() {
                s.push(y | (1u32 << n));
            }
            println!(
                "complete which={} |F|={} best|G|={} aborted={} nodes={} -> Q{} snake edges {} valid {}",
                which, fv.len(), g.len(), h.aborted, h.nodes, n + 1, s.len() - 1, check_snake(&s, n + 1)
            );
            println!("seq {}", to_trans(&s));
        }
        "coild" => {
            // exhaustive coil doubling over classes (weight w of x1, cycle type of P on support and complement)
            let nn: usize = args[3].parse().unwrap();
            let limit: u64 = args[4].parse().unwrap();
            fn parts(n: usize, maxp: usize, cur: &mut Vec<usize>, out: &mut Vec<Vec<usize>>) {
                if n == 0 { out.push(cur.clone()); return; }
                for k in (1..=maxp.min(n)).rev() { cur.push(k); parts(n - k, k, cur, out); cur.pop(); }
            }
            let mut overall = 0;
            let wf: usize = if args.len() > 5 { args[5].parse().unwrap() } else { 0 };
            for w in 1..=nn {
                if wf != 0 && w != wf { continue; }
                let mut ps1 = vec![]; parts(w, w, &mut vec![], &mut ps1);
                let mut ps2 = vec![]; parts(nn - w, nn - w, &mut vec![], &mut ps2);
                for l1 in ps1.iter() { for l2 in ps2.iter() {
                    let mut p = vec![0usize; nn]; let mut base = 0;
                    for &k in l1.iter().chain(l2.iter()) { for j in 0..k { p[base + j] = base + (j + 1) % k; } base += k; }
                    let x1: u32 = (1u32 << w) - 1;
                    let mut c = CoilD::new(nn, p.clone(), x1, limit);
                    c.push(0);
                    c.dfs();
                    let f = c.bestp.clone();
                    if f.is_empty() { println!("coild n={} w={} {:?}|{:?} none aborted {}", nn, w, l1, l2, c.aborted); continue; }
                    // build coil
                    let mut cyc: Vec<u32> = f.clone();
                    let g: Vec<u32> = f.iter().map(|&v| apply(&p, v) ^ x1).collect(); // sigma(F): from x1 to 0
                    for &y in g.iter() { cyc.push(y | (1u32 << nn)); }
                    let valid = check_coil(&cyc, nn + 1);
                    if valid && cyc.len() > overall { overall = cyc.len(); }
                    let mut cc = cyc.clone(); cc.push(cyc[0]);
                    println!("coild n={} w={} {:?}|{:?} |F|={} coil {} valid {} aborted {} nodes {} seq {}", nn, w, l1, l2, f.len(), cyc.len(), valid, c.aborted, c.nodes, to_trans(&cc));
                }}
            }
            println!("coild n={} best coil {}", nn, overall);
        }
        "revodd" => {
            // odd reversal symmetry g(x)=P(x)^e_a, P involution fixing a (a = last coord), middle edge 0--e_a
            let nn: usize = args[3].parse().unwrap();
            let limit: u64 = args[4].parse().unwrap();
            let a = nn - 1;
            let mut overall = 0usize;
            for tt in 1..=((nn - 1) / 2) {
                let mut p: Vec<usize> = (0..nn).collect();
                for k in 0..tt { p[2 * k] = 2 * k + 1; p[2 * k + 1] = 2 * k; }
                let pinv = p.clone();
                let mut h = Half::new(nn, &[], limit);
                h.perm = Some((p.clone(), pinv));
                h.mode = 3;
                h.tvec = 1u32 << a;
                h.push(0);
                h.dfs(usize::MAX);
                let f = h.bestp.clone();
                let mut s: Vec<u32> = f.iter().rev().cloned().collect();
                for &y in f.iter() { s.push(apply(&p, y) ^ (1u32 << a)); }
                let edges = s.len() - 1;
                let valid = check_snake(&s, nn);
                if valid && edges > overall { overall = edges; }
                println!("revodd n={} t={} |H|={} -> edges {} valid {} aborted {} nodes {} seq {}", nn, tt, f.len(), edges, valid, h.aborted, h.nodes, to_trans(&s));
            }
            println!("revodd n={} best edges {}", nn, overall);
        }
        "doubling" | "revsym" => {
            // args: cmd dummyfile n limit
            let nn: usize = args[3].parse().unwrap();
            let limit: u64 = args[4].parse().unwrap();
            let mode: u8 = if cmd == "doubling" { 1 } else { 2 };
            // cycle types
            fn parts(n: usize, maxp: usize, cur: &mut Vec<usize>, out: &mut Vec<Vec<usize>>) {
                if n == 0 { out.push(cur.clone()); return; }
                for k in (1..=maxp.min(n)).rev() { cur.push(k); parts(n - k, k, cur, out); cur.pop(); }
            }
            let mut ps = Vec::new();
            parts(nn, nn, &mut Vec::new(), &mut ps);
            let mut overall = 0usize;
            for lam in ps {
                if lam.iter().all(|&k| k == 1) { continue; }
                if mode == 2 && lam.iter().any(|&k| k > 2) { continue; }
                let mut p = vec![0usize; nn];
                let mut base = 0;
                for &k in lam.iter() {
                    for j in 0..k { p[base + j] = base + (j + 1) % k; }
                    base += k;
                }
                let mut pinv = vec![0usize; nn];
                for i in 0..nn { pinv[p[i]] = i; }
                let mut h = Half::new(nn, &[], limit);
                h.perm = Some((p.clone(), pinv.clone()));
                h.mode = mode;
                h.push(0);
                h.dfs(usize::MAX);
                let f = h.bestp.clone();
                let (edges, valid, seq) = if mode == 1 {
                    let mut s: Vec<u32> = f.iter().rev().cloned().collect();
                    for &y in f.iter() { s.push(apply(&p, y) | (1u32 << nn)); }
                    (s.len() - 1, check_snake(&s, nn + 1), to_trans(&s))
                } else {
                    let mut s: Vec<u32> = f.iter().rev().map(|&y| apply(&p, y)).collect();
                    s.extend_from_slice(&f[1..]);
                    (s.len() - 1, check_snake(&s, nn), to_trans(&s))
                };
                if valid && edges > overall { overall = edges; }
                println!("{} n={} type {:?} |F|={} -> edges {} valid {} aborted {} nodes {} seq {}", cmd, nn, lam, f.len(), edges, valid, h.aborted, h.nodes, seq);
            }
            println!("{} n={} best edges {}", cmd, nn, overall);
        }
        _ => panic!("unknown command"),
    }
}

// c=1 half completion and symmetric doubling searches.
// Region model: `forb` vertices may not be used (vertex-avoidance only, adjacency allowed),
// the growing path must be induced in itself.
pub struct Half {
    pub n: usize,
    pub forb: Vec<bool>,
    pub in_p: Vec<bool>,
    pub cnt_p: Vec<u8>,
    pub blk: Vec<u16>, // dynamic blocking (symmetric constraints)
    pub path: Vec<u32>,
    pub nodes: u64,
    pub limit: u64,
    pub aborted: bool,
    mark: Vec<u32>,
    stamp: u32,
    queue: Vec<u32>,
    pub perm: Option<(Vec<usize>, Vec<usize>)>, // (P, P^{-1}) on coordinates
    pub mode: u8, // 0 plain, 1 doubling (forbid P(F), P^-1(F)), 2 revsym (forbid P(H) and its nbhd)
    pub best: usize,
    pub bestp: Vec<u32>,
    pub order: u8, // 0 natural, 1 fewest-onward-first
    pub tvec: u32,
}

pub fn apply(p: &[usize], x: u32) -> u32 {
    let mut y = 0u32;
    for (i, &pi) in p.iter().enumerate() {
        if x >> i & 1 == 1 {
            y |= 1 << pi;
        }
    }
    y
}

impl Half {
    pub fn new(n: usize, forb_list: &[u32], limit: u64) -> Half {
        let nv = 1usize << n;
        let mut h = Half {
            n,
            forb: vec![false; nv],
            in_p: vec![false; nv],
            cnt_p: vec![0; nv],
            blk: vec![0; nv],
            path: Vec::new(),
            nodes: 0,
            limit,
            aborted: false,
            mark: vec![0; nv],
            stamp: 0,
            queue: Vec::with_capacity(nv),
            perm: None,
            mode: 0,
            best: 0,
            bestp: Vec::new(),
            order: 1,
            tvec: 0,
        };
        for &v in forb_list {
            h.forb[v as usize] = true;
        }
        h
    }
    pub fn gmap(&self, v: u32) -> u32 {
        let (p, _) = self.perm.as_ref().unwrap();
        let mut a = apply(p, v);
        if self.mode == 3 { a ^= self.tvec; }
        a
    }
    fn sym_block(&mut self, v: u32, d: i32) {
        if self.mode == 0 || (self.path.is_empty() && self.mode != 3) {
            return; // the start vertex itself is exempt (except odd reversal mode)
        }
        let (p, pinv) = self.perm.clone().unwrap();
        let mut a = apply(&p, v);
        let mut b = apply(&pinv, v);
        if self.mode == 3 { a ^= self.tvec; b ^= self.tvec; }
        let upd = |blk: &mut Vec<u16>, x: u32| {
            if d > 0 { blk[x as usize] += 1 } else { blk[x as usize] -= 1 }
        };
        upd(&mut self.blk, a);
        upd(&mut self.blk, b);
        if self.mode == 2 || self.mode == 3 {
            for bb in 0..self.n {
                upd(&mut self.blk, a ^ (1 << bb));
            }
        }
    }
    pub fn push(&mut self, v: u32) {
        // note: path non-empty check in sym_block uses path before push for start exemption
        let was_empty = self.path.is_empty();
        if was_empty && self.mode == 3 { self.sym_block(v, 1); }
        self.in_p[v as usize] = true;
        for b in 0..self.n {
            self.cnt_p[(v ^ (1 << b)) as usize] += 1;
        }
        self.path.push(v);
        if !was_empty {
            self.sym_block(v, 1);
        }
    }
    pub fn pop(&mut self) {
        let v = *self.path.last().unwrap();
        if self.path.len() > 1 {
            self.sym_block(v, -1);
        }
        self.path.pop();
        if self.path.is_empty() && self.mode == 3 { self.sym_block(v, -1); }
        self.in_p[v as usize] = false;
        for b in 0..self.n {
            self.cnt_p[(v ^ (1 << b)) as usize] -= 1;
        }
    }
    #[inline]
    fn fixed_bad(&self, y: u32) -> bool {
        // y may not equal its own image (would be in F ∩ P(F)) ; revsym: y may not be adjacent to P(y)
        if self.mode == 0 {
            return false;
        }
        let a = self.gmap(y);
        if a == y {
            return true;
        }
        if (self.mode == 2 || self.mode == 3) && (a ^ y).count_ones() == 1 {
            return true;
        }
        if self.mode == 1 {
            // y and P(y) would both be in F ∪ P(F) halves: y in F, P(y) in P(F): fine unless P(y) in F.
            // but if P(P(y))==y and y in F then P(y) in P(F) and y in P(F)?? handled by blk.
        }
        false
    }
    #[inline]
    pub fn legal(&self, y: u32) -> bool {
        let yu = y as usize;
        !self.forb[yu] && !self.in_p[yu] && self.cnt_p[yu] == 1 && self.blk[yu] == 0 && !self.fixed_bad(y)
    }
    fn onward(&self, y: u32) -> usize {
        let mut k = 0;
        for b in 0..self.n {
            let z = y ^ (1 << b);
            let zu = z as usize;
            if !self.forb[zu] && !self.in_p[zu] && self.cnt_p[zu] == 0 && self.blk[zu] == 0 {
                k += 1;
            }
        }
        k
    }
    fn bound(&mut self, end: u32) -> usize {
        self.stamp += 1;
        let st = self.stamp;
        self.queue.clear();
        let mut cnt = [0usize; 2];
        for b in 0..self.n {
            let y = end ^ (1 << b);
            if self.legal(y) {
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
                if self.mark[yu] == st || self.forb[yu] || self.in_p[yu] || self.cnt_p[yu] != 0 || self.blk[yu] != 0 {
                    continue;
                }
                if self.fixed_bad(y) {
                    continue;
                }
                self.mark[yu] = st;
                self.queue.push(y);
            }
        }
        let p = ((end.count_ones() + 1) & 1) as usize;
        let (cp, cq) = (cnt[p], cnt[1 - p]);
        let par = if cp == 0 { 0 } else if cp > cq { 2 * cq + 1 } else { 2 * cp };
        if self.mode == 1 {
            // orbit bound for involutions: at most one of {y, P(y)}
            let (pp, _) = self.perm.clone().unwrap();
            let mut pairs = 0usize;
            for &x in self.queue.iter() {
                let a = apply(&pp, x);
                if apply(&pp, a) == x && a > x && self.mark[a as usize] == st {
                    pairs += 1;
                }
            }
            let tot = self.queue.len() - pairs;
            return par.min(tot);
        }
        par
    }
    pub fn dfs(&mut self, stop_at: usize) {
        if self.aborted {
            return;
        }
        let len = self.path.len();
        if len > self.best {
            self.best = len;
            self.bestp = self.path.clone();
        }
        if self.best >= stop_at {
            return;
        }
        self.nodes += 1;
        if self.nodes > self.limit {
            self.aborted = true;
            return;
        }
        let end = *self.path.last().unwrap();
        let bd = self.bound(end);
        if len + bd <= self.best {
            return;
        }
        let mut cand: Vec<(usize, u32)> = Vec::with_capacity(self.n);
        for b in 0..self.n {
            let y = end ^ (1 << b);
            if self.legal(y) {
                cand.push((if self.order == 1 { self.onward(y) } else { b }, y));
            }
        }
        if self.order == 1 {
            cand.sort();
        }
        for (_, y) in cand {
            self.push(y);
            self.dfs(stop_at);
            self.pop();
            if self.best >= stop_at || self.aborted {
                return;
            }
        }
    }
}

// Coil doubling: F from 0 to x1 in Q_n, sigma(v)=P(v)^x1 with P(x1)=x1, F ∩ sigma(F) = {0,x1}.
// Coil in Q_{n+1} of length 2|F|.
pub struct CoilD {
    pub n: usize,
    pub p: Vec<usize>,
    pub pinv: Vec<usize>,
    pub x1: u32,
    pub in_p: Vec<bool>,
    pub cnt_p: Vec<u8>,
    pub blk: Vec<u16>,
    pub path: Vec<u32>,
    pub nodes: u64,
    pub limit: u64,
    pub aborted: bool,
    pub best: usize,
    pub bestp: Vec<u32>,
    mark: Vec<u32>,
    stamp: u32,
    queue: Vec<u32>,
}
impl CoilD {
    pub fn new(n: usize, p: Vec<usize>, x1: u32, limit: u64) -> CoilD {
        let nv = 1usize << n;
        let mut pinv = vec![0; n];
        for i in 0..n { pinv[p[i]] = i; }
        CoilD { n, p, pinv, x1, in_p: vec![false; nv], cnt_p: vec![0; nv], blk: vec![0; nv], path: vec![], nodes: 0, limit, aborted: false, best: 0, bestp: vec![], mark: vec![0; nv], stamp: 0, queue: Vec::with_capacity(nv) }
    }
    fn sig(&self, v: u32) -> u32 { apply(&self.p, v) ^ self.x1 }
    fn siginv(&self, v: u32) -> u32 { apply(&self.pinv, v ^ self.x1) }
    pub fn push(&mut self, v: u32) {
        self.in_p[v as usize] = true;
        for b in 0..self.n { self.cnt_p[(v ^ (1 << b)) as usize] += 1; }
        if !self.path.is_empty() && v != self.x1 {
            let a = self.sig(v); let b = self.siginv(v);
            self.blk[a as usize] += 1; self.blk[b as usize] += 1;
        }
        self.path.push(v);
    }
    fn pop(&mut self) {
        let v = self.path.pop().unwrap();
        self.in_p[v as usize] = false;
        for b in 0..self.n { self.cnt_p[(v ^ (1 << b)) as usize] -= 1; }
        if !self.path.is_empty() && v != self.x1 {
            let a = self.sig(v); let b = self.siginv(v);
            self.blk[a as usize] -= 1; self.blk[b as usize] -= 1;
        }
    }
    #[inline]
    fn legal(&self, y: u32) -> bool {
        let yu = y as usize;
        if y == self.x1 || self.in_p[yu] || self.cnt_p[yu] != 1 || self.blk[yu] != 0 { return false; }
        if self.sig(y) == y { return false; }
        true
    }
    fn bound(&mut self, end: u32) -> usize {
        self.stamp += 1; let st = self.stamp; self.queue.clear();
        let mut cnt = [0usize; 2];
        let mut touches = false;
        for b in 0..self.n { let y = end ^ (1 << b); if y == self.x1 { touches = true; } if self.legal(y) { self.mark[y as usize] = st; self.queue.push(y); } }
        let mut qi = 0;
        while qi < self.queue.len() {
            let x = self.queue[qi]; qi += 1;
            cnt[(x.count_ones() & 1) as usize] += 1;
            for b in 0..self.n {
                let y = x ^ (1 << b); let yu = y as usize;
                if y == self.x1 { touches = true; continue; }
                if self.mark[yu] == st || self.in_p[yu] || self.cnt_p[yu] != 0 || self.blk[yu] != 0 || self.sig(y) == y { continue; }
                self.mark[yu] = st; self.queue.push(y);
            }
        }
        if !touches { return 0; }
        // pairs {y, sigma(y)} with sigma(sigma(y))=y: at most one
        let mut pairs = 0;
        for &x in self.queue.iter() { let a = self.sig(x); if self.sig(a) == x && a > x && self.mark[a as usize] == st { pairs += 1; } }
        let p = ((end.count_ones() + 1) & 1) as usize;
        let (cp, cq) = (cnt[p], cnt[1 - p]);
        let par = if cp == 0 { 0 } else if cp > cq { 2 * cq + 1 } else { 2 * cp };
        par.min(self.queue.len() - pairs) + 1
    }
    pub fn dfs(&mut self) {
        if self.aborted { return; }
        self.nodes += 1;
        if self.nodes > self.limit { self.aborted = true; return; }
        let end = *self.path.last().unwrap();
        let len = self.path.len();
        if self.cnt_p[self.x1 as usize] >= 2 { return; }
        // completion
        if (end ^ self.x1).count_ones() == 1 && self.cnt_p[self.x1 as usize] == 1 && len >= 2 {
            if len + 1 > self.best { self.best = len + 1; let mut q = self.path.clone(); q.push(self.x1); self.bestp = q; }
        }
        let bd = self.bound(end);
        if len + bd <= self.best { return; }
        let mut cand = vec![];
        for b in 0..self.n { let y = end ^ (1 << b); if self.legal(y) { cand.push(y); } }
        for y in cand { self.push(y); self.dfs(); self.pop(); if self.aborted { return; } }
    }
}

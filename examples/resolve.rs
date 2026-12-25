//! Generate resolution traces for a fixed, non-cryptographic Boolean lab.
use std::io::{self, BufRead, Write};

const BASE: [(u8,u8); 10] = [(1,0), (0,1), (2,0), (0,2), (4,0), (0,4), (3,0), (4,2), (0,5), (1,6)];

fn solve(selector: u16) -> String {
    let mut clauses: Vec<_> = BASE.into_iter().enumerate()
        .filter_map(|(i,c)| (selector & (1 << i) != 0).then_some(c)).collect();
    let mut trace = Vec::new();
    let mut right = 0;
    while right < clauses.len() {
        let (p,n) = clauses[right];
        for left in 0..right {
            let (q,m) = clauses[left];
            for pivot in [1u8,2,4] {
                if (p & m | n & q) & pivot == 0 { continue; }
                let pos = (p | q) & !pivot;
                let neg = (n | m) & !pivot;
                if pos & neg != 0 || clauses.contains(&(pos,neg)) { continue; }
                clauses.push((pos,neg));
                trace.push(format!("{left},{right},{pivot},{pos},{neg}"));
                if pos | neg == 0 { return format!("UNSAT {}", trace.join(";")); }
            }
        }
        right += 1;
    }
    "SAT".into()
}

fn main() -> io::Result<()> {
    let mut out = io::BufWriter::new(io::stdout().lock());
    for line in io::stdin().lock().lines() {
        let token = line?;
        let x = token.parse::<u16>();
        match x {
            Ok(x) if token.len() <= 4 && token.bytes().all(|b| b.is_ascii_digit()) && x < 1024 =>
                writeln!(out, "{}", solve(x))?,
            _ => {
                eprintln!("expected an integer selector in 0..1023");
                std::process::exit(1);
            }
        }
    }
    out.flush()
}

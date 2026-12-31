fn main() {
    let mut acc: u64 = 0;
    for i in 0..100000u64 { acc = (acc * 33 + i) % 1000003; }
    println!("{acc}");
}

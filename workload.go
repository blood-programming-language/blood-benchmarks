package main
import "fmt"
func main() {
    var acc uint64
    for i := uint64(0); i < 100000; i++ { acc = (acc*33+i)%1000003 }
    fmt.Println(acc)
}

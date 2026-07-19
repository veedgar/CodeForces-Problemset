let n = parseInt(readline(), 10);
let x = 0;
let i = 0;

while (i < n) {
    let input = readline();
    if (input.includes("++")) {
        x++;
    } else {
        x--;
    }
    i++;
}

print(x);
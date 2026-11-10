module Arithmetic

let add a b = a + b
let subtract a b = a - b
let multiply a b = a * b

let divide a b =
    if b = 0.0 then
        failwith "Division by zero is not allowed."
    else
        a / b

printfn "Add: %f" (add 10.0 5.0)
printfn "Subtract: %f" (subtract 10.0 5.0)
printfn "Multiply: %f" (multiply 10.0 5.0)
printfn "Divide: %f" (divide 10.0 5.0)

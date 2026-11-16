module Arithmetic

let validateOperand value =
    if System.Double.IsNaN value || System.Double.IsInfinity value then
        Error "Invalid operand: NaN or Infinity is not allowed."
    elif value < 0.0 then
        Error "Invalid operand: negative numbers are not allowed."
    else
        Ok value

let add a b =
    match validateOperand a, validateOperand b with
    | Ok x, Ok y -> Ok (x + y)
    | Error msg, _ -> Error msg
    | _, Error msg -> Error msg

let subtract a b =
    match validateOperand a, validateOperand b with
    | Ok x, Ok y -> Ok (x - y)
    | Error msg, _ -> Error msg
    | _, Error msg -> Error msg

let multiply a b =
    match validateOperand a, validateOperand b with
    | Ok x, Ok y -> Ok (x * y)
    | Error msg, _ -> Error msg
    | _, Error msg -> Error msg

let divide a b =
    match validateOperand a, validateOperand b with
    | Ok x, Ok y ->
        if y = 0.0 then
            Error "Division by zero is not allowed."
        else
            Ok (x / y)
    | Error msg, _ -> Error msg
    | _, Error msg -> Error msg

printfn "add => %A" (add 10.0 5.0)
printfn "subtract => %A" (subtract 20.0 7.0)
printfn "multiply => %A" (multiply 3.0 4.0)
printfn "divide => %A" (divide 50.0 5.0)

printfn "invalid add => %A" (add -1.0 5.0)
printfn "invalid subtract => %A" (subtract 10.0 -3.0)
printfn "invalid multiply => %A" (multiply 2.0 -4.0)
printfn "invalid divide => %A" (divide 10.0 0.0)

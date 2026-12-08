open System

// ============================================================================
// 1. Функции, возвращающие кортеж (кортежные и каррированные аргументы)
// ============================================================================
let makeTupleFromTuple (a: int, b: string) = (a * 2, b.ToUpper())

let makeTupleCurried (a: int) (b: string) = (a * 2, b.ToUpper())

// ============================================================================
// 2. Обычная рекурсивная функция (сумма целых чисел в диапазоне [a..b])
// ============================================================================
let rec sumRange a b =
    if a > b then 0
    else a + sumRange (a + 1) b

// ============================================================================
// 3. Хвостовая рекурсия (сумма целых чисел в диапазоне [a..b])
// ============================================================================
let sumRangeTail a b =
    let rec loop current acc =
        if current > b then acc
        else loop (current + 1) (acc + current)
    loop a 0

// ============================================================================
// 4. Конечный автомат из 3 состояний на взаимно-рекурсивных функциях
//    (распознаёт двоичные цепочки, оканчивающиеся на "01")
// ============================================================================
let rec stateStart chars =
    match chars with
    | [] -> false
    | '0' :: tail -> stateZero tail
    | '1' :: tail -> stateStart tail
    | _ -> false

and stateZero chars =
    match chars with
    | [] -> false
    | '0' :: tail -> stateZero tail
    | '1' :: tail -> stateZeroOne tail
    | _ -> false

and stateZeroOne chars =
    match chars with
    | [] -> true
    | '0' :: tail -> stateZero tail
    | '1' :: tail -> stateStart tail
    | _ -> false

let checkBinaryEndsWith01 (input: string) =
    stateStart (Seq.toList input)

// ============================================================================
// 5. Функция с 3 целыми числами и лямбда-выражением (кортеж и каррирование)
// ============================================================================
let applyLambdaTuple (a: int, b: int, c: int, fn: int -> int -> int -> int) =
    fn a b c

let applyLambdaCurried (a: int) (b: int) (c: int) (fn: int -> int -> int -> int) =
    fn a b c

// ============================================================================
// 6. Обобщённая функция с 3 параметрами и её неявная специализация (int, float, string)
// ============================================================================
let genericTuple3 a b c = (a, b, c)

let inferredTypedTuple3 a b c =
    let _ = a + 1
    let _ = b + 1.0
    let _ = c + ""
    (a, b, c)

// ============================================================================
// 7. Двухэтапное создание обобщённых функций сложения трёх аргументов
// ============================================================================
// Этап 1: обобщённая inline-функция со статически разрешаемыми параметрами типа
let inline addThreeGeneric a b c = a + b + c

// Этап 2: конкретизация для типов int, float и string
let addThreeInt (a: int) b c = addThreeGeneric a b c
let addThreeFloat (a: float) b c = addThreeGeneric a b c
let addThreeString (a: string) b c = addThreeGeneric a b c

// ============================================================================
// 8. List comprehension для чётных элементов [1..10]: (x, x^2, x^3)
// ============================================================================
let evenPowers =
    [ for x in 1 .. 10 do
        if x % 2 = 0 then
            yield (x, x * x, x * x * x) ]

// ============================================================================
// 9. Квадраты элементов списка через свойства Head и Tail (if и pattern matching)
// ============================================================================
let rec squaresWithIf (lst: int list) =
    if lst.IsEmpty then []
    else (lst.Head * lst.Head) :: squaresWithIf lst.Tail

let rec squaresWithPatternMatching = function
    | [] -> []
    | lst -> (lst.Head * lst.Head) :: squaresWithPatternMatching lst.Tail

// ============================================================================
// 10–12. Обработка списков: map, sort, filter, fold, zip и агрегирование
// ============================================================================
let sourceList = [5; 1; 4; 2; 3; 6]

// --- Пункт 10: Вложенные вызовы функций ---
let comb1Nested =
    List.sum (List.sort (List.map (fun x -> x * 2) (List.filter (fun x -> x > 2) sourceList)))

let comb2Nested =
    List.fold (fun acc x -> acc + x) 0 (List.sort (List.map (fun x -> x * 2) (List.filter (fun x -> x > 2) sourceList)))

let comb3Nested =
    let filteredSorted = List.sort (List.filter (fun x -> x > 2) sourceList)
    let mapped = List.map (fun x -> x * 10) filteredSorted
    List.zip filteredSorted mapped

// --- Пункт 11: С использованием оператора потока |> ---
let comb1Pipe =
    sourceList
    |> List.filter (fun x -> x > 2)
    |> List.map (fun x -> x * 2)
    |> List.sort
    |> List.sum

let comb2Pipe =
    sourceList
    |> List.filter (fun x -> x > 2)
    |> List.map (fun x -> x * 2)
    |> List.sort
    |> List.fold (fun acc x -> acc + x) 0

let comb3Pipe =
    sourceList
    |> List.filter (fun x -> x > 2)
    |> List.sort
    |> fun xs -> List.zip xs (List.map (fun x -> x * 10) xs)

// --- Пункт 12: С использованием оператора композиции >> ---
let pipeline1 =
    List.filter (fun x -> x > 2)
    >> List.map (fun x -> x * 2)
    >> List.sort
    >> List.sum

let pipeline2 =
    List.filter (fun x -> x > 2)
    >> List.map (fun x -> x * 2)
    >> List.sort
    >> List.fold (fun acc x -> acc + x) 0

let pipeline3 =
    List.filter (fun x -> x > 2)
    >> List.sort
    >> (fun xs -> List.zip xs (List.map (fun x -> x * 10) xs))

let comb1Comp = pipeline1 sourceList
let comb2Comp = pipeline2 sourceList
let comb3Comp = pipeline3 sourceList

// ============================================================================
// Точка входа и вывод результатов всех заданий
// ============================================================================
[<EntryPoint>]
let main _ =
    printfn "1. Кортеж (кортежный вызов): %A" (makeTupleFromTuple (7, "fsharp"))
    printfn "1. Кортеж (каррированный вызов): %A\n" (makeTupleCurried 7 "fsharp")

    printfn "2. Обычная рекурсия (сумма 1..10): %d" (sumRange 1 10)
    printfn "3. Хвостовая рекурсия (сумма 1..10): %d\n" (sumRangeTail 1 10)

    printfn "4. Конечный автомат (оканчивается на '01'):"
    printfn "   '101' -> %b" (checkBinaryEndsWith01 "101")
    printfn "   '110' -> %b\n" (checkBinaryEndsWith01 "110")

    let sum3Lambda = fun x y z -> x + y + z
    printfn "5. Лямбда-суммирование (кортеж): %d" (applyLambdaTuple (10, 20, 30, sum3Lambda))
    printfn "5. Лямбда-суммирование (каррирование): %d\n" (applyLambdaCurried 10 20 30 sum3Lambda)

    printfn "6. Обобщённый кортеж: %A" (genericTuple3 true 'A' 42)
    printfn "6. Кортеж с выведенными типами (int, float, string): %A\n" (inferredTypedTuple3 7 3.14 "ИУ5-31Б")

    printfn "7. Двухэтапное сложение (int): %d" (addThreeInt 10 20 30)
    printfn "7. Двухэтапное сложение (float): %.2f" (addThreeFloat 1.5 2.5 3.0)
    printfn "7. Двухэтапное сложение (string): %s\n" (addThreeString "ПиК" "ЯП " "F#")

    printfn "8. List comprehension (чётные 1..10 -> x, x^2, x^3): %A\n" evenPowers

    let nums = [1; 2; 3; 4; 5]
    printfn "9. Квадраты (через if): %A" (squaresWithIf nums)
    printfn "9. Квадраты (через pattern matching): %A\n" (squaresWithPatternMatching nums)

    printfn "10. Вложенные вызовы -> sum: %d | fold: %d | zip: %A" comb1Nested comb2Nested comb3Nested
    printfn "11. Оператор потока |> -> sum: %d | fold: %d | zip: %A" comb1Pipe comb2Pipe comb3Pipe
    printfn "12. Композиция >>      -> sum: %d | fold: %d | zip: %A" comb1Comp comb2Comp comb3Comp

    0

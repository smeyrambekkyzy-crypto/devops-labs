function add(a, b) {
    if (typeof a !== "number" || typeof b !== "number" || isNaN(a) || isNaN(b)) {
        return "Ошибка: введите числа!";
    }
    return a + b;
}

function subtract(a, b) {
    if (typeof a !== "number" || typeof b !== "number" || isNaN(a) || isNaN(b)) {
        return "Ошибка: введите числа!";
    }
    return a - b;
}

function multiply(a, b) {
    if (!Number.isFinite(a) || !Number.isFinite(b)) {
        return "Ошибка: введите два числа!";
    }
    return a * b;
}

function divide(a, b) {
    if (!Number.isFinite(a) || !Number.isFinite(b)) {
        return "Ошибка: введите два числа!";
    }

    if (b == 0) {
        return "Ошибка: делить на ноль нельзя!";
    }

    return a / b;
}

console.log("Сумма:", add(10, 5));
console.log("Ошибка:", add("abc", 5));

console.log("Разность:", subtract(10, 5));
console.log("Ошибка:", subtract(10, "abc"));

console.log("Произведение:", multiply(10, 5));
console.log("Ошибка:", multiply("abc", 5));

console.log("Частное:", divide(10, 5));
console.log("Ошибка:", divide(10, "abc"));
console.log("Деление на ноль:", divide(10, 0));
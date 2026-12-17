// LC 155. Min Stack

const MinStack = function() {
    this.stack = [];
};

/**
 * @param {number} value
 * @return {void}
 */
MinStack.prototype.push = function(value) {
    this.stack.push(value);
};

/**
 * @return {void}
 */
MinStack.prototype.pop = function() {
    this.stack.pop();
};

/**
 * @return {number}
 */
MinStack.prototype.top = function() {
    return this.stack[this.stack.length - 1];
};

/**
 * @return {number}
 */
MinStack.prototype.getMin = function() {
    let min = this.stack[0];
    for (let i = 1; i < this.stack.length; i++) {
        if (this.stack[i] < min) min = this.stack[i];
    }
    return min;
};


// O(1) version: keep a parallel minStack where minStack[i] is the minimum of
// the first i+1 values. getMin() just reads its top -- O(1) for every op.
// Named differently to avoid re-declaring the const `MinStack` above.
const MinStackOptimized = function() {
    this.stack = [];    // values
    this.minStack = []; // running minimums, one entry per push
};

MinStackOptimized.prototype.push = function(value) {
    this.stack.push(value);
    const prevMin = this.minStack.length
        ? this.minStack[this.minStack.length - 1]
        : Infinity;
    this.minStack.push(Math.min(value, prevMin));
};

MinStackOptimized.prototype.pop = function() {
    this.stack.pop();
    this.minStack.pop(); // pop in lockstep so the two stacks stay aligned
};

MinStackOptimized.prototype.top = function() {
    return this.stack[this.stack.length - 1];
};

MinStackOptimized.prototype.getMin = function() {
    return this.minStack[this.minStack.length - 1];
};
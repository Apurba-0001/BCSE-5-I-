#include <stdio.h>

#define MAX_INPUT 100
#define NUM_STATES 3
#define NUM_SYMBOLS 2

// Transition table
// transition[state][symbol]
int transition[NUM_STATES][NUM_SYMBOLS] = {
    {0, 1},  // q0: 0 -> q0, 1 -> q1
    {1, 2},  // q1: 0 -> q2, 1 -> q1
    {2, 2}   // q2: 0 -> q2, 1 -> q2
};

// Convert input character to symbol index
int symbolIndex(char c) {
    if (c == '0')
        return 0;
    if (c == '1')
        return 1;

    return -1;
}

int main() {
    char input[MAX_INPUT];

    // Start state
    int currentState = 0;

    printf("Enter a binary token: ");
    scanf("%99s", input);

    // Process input one character at a time
    for (int i = 0; input[i] != '\0'; i++) {

        int symbol = symbolIndex(input[i]);

        // Check for invalid input
        if (symbol == -1) {
            printf("Invalid symbol '%c'.\n", input[i]);
            printf("Token rejected.\n");
            return 0;
        }

        // DFA transition
        currentState = transition[currentState][symbol];

        printf("Read '%c' -> q%d\n",
               input[i], currentState);
    }

    // q2 is the accepting state
    if (currentState == 2)
        printf("Token accepted.\n");
    else
        printf("Token rejected.\n");

    return 0;
}
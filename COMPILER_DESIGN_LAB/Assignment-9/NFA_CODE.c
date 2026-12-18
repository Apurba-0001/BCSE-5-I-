#include <stdio.h>
#include <string.h>
#include <ctype.h>

#define MAX 100

/* Check Identifier using NFA */
int identifierNFA(char str[])
{
    int i;
    int state = 0;

    /*
        NFA for identifier:

        q0 --letter--> q1
        q1 --letter/digit--> q1

        q1 is final state.
    */

    if (str[0] == '\0')
        return 0;

    /* q0 */
    if (isalpha(str[0]))
        state = 1;
    else
        return 0;

    /* q1 */
    for (i = 1; str[i] != '\0'; i++)
    {
        if (isalpha(str[i]) || isdigit(str[i]))
            state = 1;
        else
            return 0;
    }

    return state == 1;
}


/* Check Constant using NFA */
int constantNFA(char str[])
{
    int state = 0;
    int i = 0;

    /*
        NFA for constant:

        q0 --digit--> q1
        q1 --digit--> q1
        q1 --'.'----> q2
        q2 --digit--> q3
        q3 --digit--> q3

        q1 and q3 are final states.
    */

    if (str[0] == '\0')
        return 0;

    while (str[i] != '\0')
    {
        if (state == 0)
        {
            if (isdigit(str[i]))
                state = 1;
            else
                return 0;
        }
        else if (state == 1)
        {
            if (isdigit(str[i]))
                state = 1;
            else if (str[i] == '.')
                state = 2;
            else
                return 0;
        }
        else if (state == 2)
        {
            if (isdigit(str[i]))
                state = 3;
            else
                return 0;
        }
        else if (state == 3)
        {
            if (isdigit(str[i]))
                state = 3;
            else
                return 0;
        }

        i++;
    }

    return (state == 1 || state == 3);
}


/* Check Operator using NFA */
int operatorNFA(char str[])
{
    if (str[0] == '\0')
        return 0;

    /* Single character operators */
    if (strlen(str) == 1)
    {
        if (str[0] == '+' ||
            str[0] == '-' ||
            str[0] == '*' ||
            str[0] == '/' ||
            str[0] == '=' ||
            str[0] == '<' ||
            str[0] == '>')
        {
            return 1;
        }

        return 0;
    }

    /* Two-character operators */
    if (strlen(str) == 2)
    {
        if ((str[0] == '=' && str[1] == '=') ||
            (str[0] == '<' && str[1] == '=') ||
            (str[0] == '>' && str[1] == '='))
        {
            return 1;
        }
    }

    return 0;
}


/* Main function */
int main(void)
{
    char str[MAX];
    int choice;

    do
    {
        printf("1. Check Identifier\n");
        printf("2. Check Constant\n");
        printf("3. Check Operator\n");
        printf("4. Exit\n");

        printf("\nEnter your choice: ");
        scanf("%d", &choice);

        if (choice >= 1 && choice <= 3)
        {
            printf("Enter string: ");
            scanf("%99s", str);
        }

        switch (choice)
        {
            case 1:
                if (identifierNFA(str))
                    printf("Accepted: Valid Identifier\n");
                else
                    printf("Rejected: Invalid Identifier\n");
                break;

            case 2:
                if (constantNFA(str))
                    printf("Accepted: Valid Constant\n");
                else
                    printf("Rejected: Invalid Constant\n");
                break;

            case 3:
                if (operatorNFA(str))
                    printf("Accepted: Valid Operator\n");
                else
                    printf("Rejected: Invalid Operator\n");
                break;

            case 4:
                printf("Exiting...\n");
                break;

            default:
                printf("Invalid choice!\n");
        }

    } while (choice != 4);

    return 0;
}

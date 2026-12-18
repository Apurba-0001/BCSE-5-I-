#include <stdio.h>
#include <string.h>

#define SIZE 1000

void insert(char text[], int *length, int position, char value[])
{
    int i;
    int value_length = (int)strlen(value);

    if (position < 0 || position > *length || *length + value_length >= SIZE) {
        printf("Invalid position. Use an index from 0 to %d.\n", *length);
        return;
    }

    for (i = *length; i >= position; i--) {
        text[i + value_length] = text[i];
    }
    for (i = 0; i < value_length; i++) {
        text[position + i] = value[i];
    }
    *length += value_length;
    printf("Text inserted.\n");
}

void delete_part(char text[], int *length, int position, int count)
{
    int i;

    if (position < 0 || position + count > *length) {
        printf("Invalid position.\n");
        return;
    }

    for (i = position; i <= *length - count; i++) {
        text[i] = text[i + count];
    }
    *length -= count;
}

void delete_word(char text[], int *length)
{
    int word, current = 0;
    int start = 0, end;

    printf("Enter word number to delete: ");
    scanf("%d", &word);

    while (start < *length) {
        while (start < *length && text[start] == ' ') {
            start++;
        }
        if (start == *length) {
            break;
        }

        current++;
        end = start;
        while (end < *length && text[end] != ' ') {
            end++;
        }

        if (current == word) {
            if (end < *length && text[end] == ' ') {
                end++;
            } else if (start > 0 && text[start - 1] == ' ') {
                start--;
            }
            delete_part(text, length, start, end - start);
            printf("Word deleted.\n");
            return;
        }
        start = end;
    }

    printf("Word not found.\n");
}

void delete_sentence(char text[], int *length)
{
    int sentence, current = 0;
    int start = 0, end;

    printf("Enter sentence number to delete: ");
    scanf("%d", &sentence);

    while (start < *length) {
        while (start < *length && text[start] == ' ') {
            start++;
        }
        if (start == *length) {
            break;
        }

        current++;
        end = start;
        while (end < *length && text[end] != '.' && text[end] != '!' && text[end] != '?') {
            end++;
        }
        if (end < *length) {
            end++;
        }

        if (current == sentence) {
            while (end < *length && text[end] == ' ') {
                end++;
            }
            delete_part(text, length, start, end - start);
            printf("Sentence deleted.\n");
            return;
        }
        start = end;
    }

    printf("Sentence not found.\n");
}

int main(void)
{
    char text[SIZE] = "";
    char input[SIZE];
    int length = 0;
    int choice, position;

    while (1) {
        printf("\n1. Insert character\n");
        printf("2. Delete character\n");
        printf("3. Insert word\n");
        printf("4. Delete word\n");
        printf("5. Insert sentence\n");
        printf("6. Delete sentence\n");
        printf("7. Display text\n");
        printf("8. Exit\n");
        printf("Enter choice: ");
        scanf("%d", &choice);

        switch (choice) {
        case 1:
            printf("Enter one character: ");
            scanf(" %c", &input[0]);
            input[1] = '\0';
            printf("Enter index: ");
            scanf("%d", &position);
            insert(text, &length, position, input);
            break;

        case 2:
            printf("Enter character index: ");
            scanf("%d", &position);
            delete_part(text, &length, position, 1);
            break;

        case 3:
            printf("Enter word: ");
            scanf("%998s", input);
            strcat(input, " ");
            printf("Enter index: ");
            scanf("%d", &position);
            insert(text, &length, position, input);
            break;

        case 4:
            delete_word(text, &length);
            break;

        case 5:
            printf("Enter sentence: ");
            scanf(" %998[^\n]", input);
            strcat(input, " ");
            printf("Enter index: ");
            scanf("%d", &position);
            insert(text, &length, position, input);
            break;

        case 6:
            delete_sentence(text, &length);
            break;

        case 7:
            printf("\nText: %s\n", text[0] == '\0' ? "(empty)" : text);
            break;

        case 8:
            printf("Exiting...\n");
            return 0;

        default:
            printf("Invalid choice.\n");
        }
    }
}

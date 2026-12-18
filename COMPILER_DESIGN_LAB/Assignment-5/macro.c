#include <stdio.h>
#include <string.h>

struct Macro {
    char name[20];
    char body[20][100];
    int lines;
};

int main() {
    FILE *fp;
    char line[100], word1[20], word2[20];
    struct Macro m;
    m.lines = 0;

    /* PASS 1: Store Macro Definition */

    fp = fopen("input.txt", "r");
    if (fp == NULL) {
        printf("Error: Cannot open input.txt\n");
        return 1;
    }

    while (fgets(line, sizeof(line), fp)) {
        sscanf(line, "%s", word1);

        if (strcmp(word1, "MACRO") == 0) {
            /* Read macro header */
            if (fgets(line, sizeof(line), fp) == NULL)
                break;

            sscanf(line, "%s", m.name);

            /* Read macro body */
            while (fgets(line, sizeof(line), fp)) {
                sscanf(line, "%s", word1);

                if (strcmp(word1, "MEND") == 0)
                    break;

                strcpy(m.body[m.lines], line);
                m.lines++;
            }
        }
    }

    fclose(fp);

    /* PASS 2: Expand Macro */
    fp = fopen("input.txt", "r");
    if (fp == NULL) {
        printf("Error: Cannot open input.txt\n");
        return 1;
    }

    printf("Expanded Program:\n\n");

    while (fgets(line, sizeof(line), fp)) {
        sscanf(line, "%s", word1);

        if (strcmp(word1, "MACRO") == 0) {
            /* Skip macro definition */
            while (fgets(line, sizeof(line), fp)) {
                sscanf(line, "%s", word1);
                if (strcmp(word1, "MEND") == 0)
                    break;
            }
        }
        else if (strcmp(word1, m.name) == 0) {
            for (int i = 0; i < m.lines; i++)
                printf("%s", m.body[i]);
        }
        else {
            printf("%s", line);
        }
    }

    fclose(fp);

    return 0;
}
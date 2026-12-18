#include <stdio.h>
struct ESTAB {
    char symbol[20];
    int address;
};
int main() {
    struct ESTAB table[100];
    int progaddr, csaddr, cslth;
    int n, i, count = 0;
    char csname[20];
    printf("Enter Program Address: ");
    scanf("%d", &progaddr);
    csaddr = progaddr;
    printf("\nEnter number of control sections: ");
    scanf("%d", &n);
    for(i = 0; i < n; i++) {
        int symCount, j;
        int relAddr;
        printf("\nEnter Control Section Name: ");
        scanf("%s", csname);
        printf("Enter Control Section Length: ");
        scanf("%d", &cslth);
        printf("Enter number of external symbols: ");
        scanf("%d", &symCount);
        printf("\nControl Section Address = %d\n", csaddr);
        for(j = 0; j < symCount; j++) {
            printf("Enter Symbol Name: ");
            scanf("%s", table[count].symbol);
            printf("Enter Relative Address: ");
            scanf("%d", &relAddr);
            table[count].address = csaddr + relAddr;
            count++;
        }
        csaddr = csaddr + cslth;
    }
    printf("\n\nExternal Symbol Table (ESTAB)\n");
    printf("-------------------------------\n");
    printf("Symbol\tAddress\n");
    for(i = 0; i < count; i++) {
        printf("%s\t%d\n", table[i].symbol, table[i].address);
    }
    return 0;
}
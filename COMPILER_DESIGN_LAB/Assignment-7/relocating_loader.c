#include <stdio.h>
int main()
{
    int originalStart, loadAddress;
    int relocationFactor;
    int n, i;
    int address;
    printf("Enter original starting address: ");
    scanf("%d", &originalStart);
    printf("Enter loading address: ");
    scanf("%d", &loadAddress);
    relocationFactor = loadAddress - originalStart;
    printf("\nRelocation Factor = %d\n", relocationFactor);
    printf("\nEnter number of relocatable addresses: ");
    scanf("%d", &n);
    printf("\nEnter the addresses:\n");
    for(i = 0; i < n; i++)
    {
        scanf("%d", &address);
        printf("Original Address = %d", address);
        printf(" --> Relocated Address = %d\n", address + relocationFactor);
    }
    return 0;
}
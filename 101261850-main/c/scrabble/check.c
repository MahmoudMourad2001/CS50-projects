#include <cs50.h>
#include <stdio.h>
#include <string.h>
#include <ctype.h>
int POINTS[] = {1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10};

char puzzle[]= {'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'};
int main(void)
{
    string n =get_string("before: ");
    char b='a';

    printf("after: ");
    for(int i=0;i<26;i++)
    {

    }
    for(int i =0;i<strlen(n);i++)
    {
        if(isupper(n[i]))
        {
            printf("%i ", tolower(n[i]));
        }

        printf("%i ",n[i]);
    }
    printf("\n");
}

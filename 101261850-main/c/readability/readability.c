#include <cs50.h>
#include <stdio.h>
#include <string.h>
#include <ctype.h>

int main(void)
{
    string n =get_string("before: ");

    printf("after: ");
    for(int i =0;i<strlen(n);i++)
    {
        if(islower(n[i]))
        {
            printf("%c", toupper(n[i]));
        }
    }
    printf("\n");
}

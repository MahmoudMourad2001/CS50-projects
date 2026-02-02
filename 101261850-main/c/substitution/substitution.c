#include <cs50.h>
#include <ctype.h>
#include <stdio.h>
#include <string.h>
bool IsValidKey(string key);
int main(int argc, string argv[])
{
    if (argc != 2)
    {
        printf("error you need argument\n");
        return 1;
    }


     string key =  argv[1] ;
        for (int i = 0; i < strlen(key); i++)
        {

            if (isupper(key[i]))
            {
                printf("%c", tolower(key[i]));
            }
            else
            {
              printf("%c",key[i] );
            }

        }
        printf("\n");


}
bool IsValidKey(string key)
{
    if( strlen(key) != 26)
    {
        return false;
    }
    bool v[26] = {false};
}

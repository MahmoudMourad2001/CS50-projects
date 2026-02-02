#include <cs50.h>
#include <stdlib.h>
#include <stdio.h>

int main(void)
{
    long visanum = 0;

    long newvisa = visanum;
    long validvisa = visanum;
    int lastdigit = newvisa % 10;
    int lastdigit2 = 0;
    int checkdigit1 = 0;
    int checkdigit2 = 0;
    int sum = 0;
    int sum2 = 0;
    int sum3 = 0;
    int counter = 0;
    // printf("%d \n", lastdigit);
    // printf("%ld\n", newvisa);
    do
    {
        visanum = get_long( "inter your visa number ");
    }
    while (visanum == 0);
    validvisa = visanum;
    newvisa = visanum;
    do
    {
      validvisa = validvisa / 10;
        counter++;
        //printf("%d\n", counter);
    }
    while (validvisa != 0);

    if (counter >= 13)
    {

        for (int i = 1; i <= counter; i++)
        {
            lastdigit = newvisa % 10;
            newvisa = newvisa / 10;

             //printf("lastdigit :%d \n", lastdigit);

            if (i % 2 != 0)
            {

                 //printf("lastdigitin :%d \n", lastdigit);
             sum = sum + lastdigit;

            }
            if( i == counter-1)
            {
               checkdigit1 = lastdigit;
            }

             checkdigit2 = lastdigit;
             //printf(" sum :%d \n", sum);
        }
        printf("checkdigit2 =%i \n",checkdigit2 );
        newvisa = visanum;
        for (int i = 1; i <= counter; i++)
        {
            lastdigit = newvisa % 10;
            newvisa = newvisa / 10;

            if (i % 2 == 0)
            {
                lastdigit2 = 2 * lastdigit;
                //printf("lastdigit2 :%d \n", lastdigit2);
                if (lastdigit2 >= 10)
                {
                    lastdigit2 = lastdigit2 % 10 + lastdigit2 / 10;
                }

                sum2 = sum2 + lastdigit2;


            }

          //   printf("sum2: %d \n", sum2);
        }
        printf("checkdigit1 =%i \n",checkdigit1 );
        sum3 = sum + sum2;
        if (lastdigit2 > 10)
                {
                    lastdigit2 = lastdigit2 % 10 + lastdigit2 / 10;
                }
        // printf("sum3: %d \n", sum3);
                if (sum3 % 10 == 0)
        {
            if (counter == 15 && checkdigit2 == 3 && (checkdigit1 == 4 || checkdigit1 == 7))
            {
                printf("AMEX\n");
            }
            else if (counter == 16 && checkdigit2 == 5 && (checkdigit1 >= 1 && checkdigit1 <= 5))
            {
                printf("MASTERCARD\n");
            }
            else if ((counter == 13 || counter == 16) && checkdigit2 == 4)
            {
                printf("VISA\n");
            }
            else
            {
                printf("INVALID\n");
            }
        }
        else
        {
            printf("INVALID\n");
        }
        }
        else
        {
            printf("INVALID\n");
        }
}

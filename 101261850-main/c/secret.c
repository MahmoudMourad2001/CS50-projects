#include <stdio.h>
#include <cs50.h>
bool chack_phrase(string phrase);
int main(void)
{
 string phrase = get_string("what is the secret :");
 bool correct = chack_phares(pharse);
 if (correct == true)
 {
    printf("come in ! \n");
 }
}
bool chack_phrase(string phrase)
{
    string password =" please";
    if(strcmp(phrase,password)=0)
    {
        return true;
    }
    return false;
}

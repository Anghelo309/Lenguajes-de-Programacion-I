//calcular el factorial de un numero entero n
#include <iostream>
using namespace std;
int main()
{
    int i, n;
    long long factorial=1;
    char respuesta;
    do {
        cout<<"que numero desea calcular el factorial: ";
        cin>>n;
        if(n<0)
        	cout<<"ERROR:el numero ingresado debe de ser mayor a cero"<<endl;
        else{
        	factorial=1;
        	for (i=1;i<=n;i++)
            factorial*= i;
            cout<<"el factorial de "<<n<< " es: "<<factorial<<endl;
        }
        cout<<"el factorial de "<<n<< " es: "<<factorial<<endl;
        cout<<"desea calcular otro factorial (s/n)"<< endl;
        cin >> respuesta;
    } while (respuesta == 's' || respuesta == 'S');

    return 0;
}
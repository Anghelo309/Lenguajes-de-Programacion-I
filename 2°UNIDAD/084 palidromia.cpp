/*
La empresa "SeguriPuno" valida codigos y frases de acceso. Una frase
es valida si es palindroma (se lee igual al derecho y al reves),
ignorando espacios, mayusculas y signos de puntuacion.

Entradas: Texto ingresado por el usuario (frase o palabra).
Salidas: Texto normalizado y mensaje indicando si es palindromo o no.
*/

#include<iostream>
#include<string>
#include<cctype>
using namespace std;

int main()
{
    string texto,limpio;
    char opcion;

    do {
        limpio="";

        cout<<"Ingrese el texto: ";
        getline(cin,texto);

        for(size_t i=0;i<texto.length();i++)
            if(isalnum((unsigned char)texto[i]))
                limpio+=tolower((unsigned char)texto[i]);

        bool esPalindromo=true;
        size_t n=limpio.length();

        for(size_t i=0;i<n/2;i++)
            if(limpio[i]!=limpio[n-1-i])
                esPalindromo=false;

        cout<<"Texto normalizado: "<<limpio<<endl;

        if(esPalindromo)
            cout<<"Resultado: SI es palindromo"<<endl;
        else
            cout<<"Resultado: NO es palindromo"<<endl;

        cout<<"Desea probar otro texto? (s/n): ";
        cin>>opcion;
        cin.ignore();

        cout<<endl;

    } while(opcion=='s' || opcion=='S');

    return 0;
}
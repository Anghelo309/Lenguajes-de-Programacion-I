#include <iostream>

using namespace std;

int esc(int n) {
    if(n==1)
        return 1;

    if(n==2)
        return 2;

    return esc(n-1)+esc(n-2);
}

int main() {
    int n,i;
    char op;

    do {
        do {
            cout<<"Ingrese n (n>=1): ";
            cin>>n;
        } while(n<1);

        cout<<"\nn\tesc(n)\n";

        for(i=1;i<=n;i++)
            cout<<i<<"\t"<<esc(i)<<"\n";

        cout<<"\nResultado: "<<esc(n)<<"\n";

        cout<<"\nDesea continuar? (s/n): ";
        cin>>op;
        cout<<"\n";
    } while(op=='s' || op=='S');

    return 0;
}
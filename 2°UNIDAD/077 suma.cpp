#include<iostream>
using namespace std;

int factorial(int n){
	if(n==0)
		return 1;
	else 
		return factorial(n-1)*n;
	}
int suma(int n){
    if(n==0)
        return 0;
    else
        return factorial(n)+suma(n-1);
    
}

int main(){
    int n;
    cout<<"\t Ingrese un numero entero y positivo n : ";
    cin>>n;
    cout<<"La suma de 1 hasta "<<n<<" es : "<<suma(n)<<endl;
    
}
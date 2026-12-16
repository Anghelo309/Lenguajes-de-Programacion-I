#include<iostream>
using namespace std;

int fibo(int n){
	
	if(n<=1)
		return n;
	else 
		return fibo(n-1)+fibo(n-2);
	}

int main(){
    int n;
    cout<<"\t Ingrese un numero entero y positivo n : ";
    cin>>n;
    cout<<"La seri de fibonacci de 0 hasta "<<n<<" es : "<<fibo(n)<<endl;
    
}
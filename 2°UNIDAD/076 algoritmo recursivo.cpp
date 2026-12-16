#include<iostream>
using namespace std;
factorial(int n){
	if(n==0)
	return 1;
	else 
	return factorial(n-1)*n; 
}
int main (){
	int n;
	cout<<"\t Ingrese un  nuero entero y positivo n : ";
	cin>>n;
	cout<<"El factorial de "<<" es : "<<factorial(n)<<endl;
}
#include<iostream>
using namespace std;
int serieFivonaci(int n);
int main() {
	cout << "Serie fivonaci del 1 al 10 es: "<<endl;
	int total=serieFivonaci(10);
	
	return 0;
}
int serieFivonaci(int n) {
	int a=0,b=1,c;
	for(int i=1;i<=n; i++) {
		cout << a <<", ";
		c=a+b;
		a=b;
		b=c;
	}
	
 return 1;
}
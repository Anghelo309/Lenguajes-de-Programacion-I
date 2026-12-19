#include<iostream>
#include<string>
#include<algorithm>
using namespace std;
int main (){
	string s="anita lava la tina";
	cout<<count(s.begin(),s.end(),'a')<<endl;
	
	reverse(s.begin(),s.end());
	cout<<s<<endl;
	
	transform(s.begin(),s.end(),
			  s.begin(),::toupper);
	cout<<s<<endl;
			  
	sort(s.begin(),s.end());
	cout<<s<<endl;
}
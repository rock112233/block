#include <iostream>
#include <iomanip>
#include <openssl/sha.h>
using namespace std;
int main() {
string input = "Hello World";
unsigned char hash[SHA256_DIGEST_LENGTH];

SHA256((unsigned char*)input.c_str(), input.size(), hash); cout << "SHA-256 Hash: ";
for(int i = 0; i < SHA256_DIGEST_LENGTH; i++)
printf("%02x", hash[i]);
cout << endl;
return 0;
}

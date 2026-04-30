#include <iostream>
#include <iomanip>

#include <sstream>
#include <openssl/sha.h>
using namespace std;
string sha256(const string &input) {
unsigned char hash[SHA256_DIGEST_LENGTH];

SHA256((const unsigned char*)input.c_str(), input.size(), hash);
stringstream ss;
for(int i = 0; i < SHA256_DIGEST_LENGTH; i++) {
ss << hex << setw(2) << setfill('0') << (int)hash[i];
}
return ss.str();
}
int main() {
string input;
cout << "Enter text: ";
getline(cin, input);
string output = sha256(input);
cout << "SHA-256 Hash: " << output << endl;
return 0;
}

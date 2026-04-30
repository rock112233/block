#include <iostream>
#include <iomanip>
#include <sstream>
#include <openssl/sha.h>
using namespace std;
// Function to generate SHA-256 hash
string generateSHA256(const string& input) {
unsigned char hash[SHA256_DIGEST_LENGTH];
// Compute SHA-256 hash
SHA256(reinterpret_cast<const unsigned char*>(input.c_str()), input.length(), hash);
// Convert the hash to hexadecimal format
stringstream ss;
for (int i = 0; i < SHA256_DIGEST_LENGTH; i++) { ss << hex << setw(2) << setfill('0') <<
(int)hash[i]; }
return ss.str();
}
int main() {
string text1 = "Hello World";
string text2 = "Hello world";
cout << "Input 1: " << text1 << endl;
cout << "SHA-256: " << generateSHA256(text1) << endl << endl;
cout << "Input 2: " << text2 << endl;
cout << "SHA-256: " << generateSHA256(text2) << endl;
return 0;
}

"""Difference:
The SHA-256 hashes of "Hello World" and "Hello world" are completely different
because SHA-256 is a case-sensitive cryptographic hash function that produces a unique
fixed-length output for every distinct input. Although the two strings differ only by the
capitalization of the letter “W” in “World,” this small change alters their ASCII values
(uppercase W = 87, lowercase w = 119), which in turn changes the binary representation of
the input. Due to the avalanche effect, even a one-character modification results in a
drastically different hash, ensuring strong data integrity and security. This property makes
SHA-256 highly reliable for applications such as password hashing, digital signatures, and
blockchain technology, as it guarantees that even the slightest alteration in input produces an
entirely unrelated 256-bit (64- character hexadecimal) output.  """

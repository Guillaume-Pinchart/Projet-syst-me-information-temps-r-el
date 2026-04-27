#include <iostream>
#include <fstream>
#include <chrono>
#include <random>

using namespace std;
using namespace std::chrono;

int main(){
    ofstream file("C:/Users/guill/Documents/souffrance/Info/Projet/C/times.txt");

    random_device rd;
    mt19937 gen(rd());
    uniform_int_distribution<long long> dist(1, 10000000000);

    const int N = 20000;

    for(int i = 0; i < N; i++){
        long long num1 = dist(gen);
        long long num2 = dist(gen);

        auto start = high_resolution_clock::now();

        for(int k = 0; k < 1000; k++){
            volatile long long prod = num1 * num2;
        }

        auto end = high_resolution_clock::now();

        double duration = std::chrono::duration_cast<std::chrono::duration<double>>(end - start).count();

        file << duration << endl;
    }

    file.close();

    return 0;
}

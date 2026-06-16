#include <iostream>
#include <fstream>

using namespace std;

ofstream traceFile;
int nodeId = 0;

int fibonacci(int n, int parentId)
{
    int currentId = ++nodeId;

    traceFile << currentId << " "
              << parentId << " "
              << "fib(" << n << ")" << endl;

    if (n <= 1)
        return n;

    return fibonacci(n - 1, currentId)
         + fibonacci(n - 2, currentId);
}

int main()
{
    int n;

    cout << "Enter n: ";
    cin >> n;

    traceFile.open("trace.txt");

    fibonacci(n, 0);

    traceFile.close();

    cout << "Trace generated successfully!" << endl;

    return 0;
}
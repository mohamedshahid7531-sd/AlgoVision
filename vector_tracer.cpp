#include <iostream>
#include <fstream>
#include <vector>

using namespace std;

int main()
{
    ofstream trace("trace.txt");

    vector<int> v;

    for(int i=0;i<20;i++)
    {
        v.push_back(i);

        trace
            << "SIZE "
            << v.size()
            << " CAPACITY "
            << v.capacity()
            << endl;
    }

    trace.close();
}
#include <iostream>
#include <fstream>
#include <vector>

using namespace std;

int main()
{
    vector<int> arr = {1, 3, 5, 7, 9, 11, 13};
    int target = 11;

    ofstream trace("trace.txt");

    int low = 0;
    int high = arr.size() - 1;

    while(low <= high)
    {
        int mid = low + (high - low) / 2;

        trace << "LOW " << low
              << " HIGH " << high
              << " MID " << mid
              << " VALUE " << arr[mid]
              << endl;

        if(arr[mid] == target)
        {
            trace << "FOUND " << mid << endl;
            break;
        }
        else if(arr[mid] < target)
        {
            low = mid + 1;
        }
        else
        {
            high = mid - 1;
        }
    }

    trace.close();

    cout << "Binary Search Trace Generated!\n";
}
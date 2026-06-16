#include <iostream>
#include <fstream>
#include <vector>

using namespace std;

ofstream traceFile;
vector<bool> visited;

void dfs(int node, vector<vector<int>>& graph)
{
    visited[node] = true;

    traceFile << node << " ";

    for(int neighbor : graph[node])
    {
        if(!visited[neighbor])
        {
            dfs(neighbor, graph);
        }
    }
}

int main()
{
    vector<vector<int>> graph(5);

    graph[1] = {2, 3};
    graph[2] = {1, 4};
    graph[3] = {1, 4};
    graph[4] = {2, 3};

    visited.resize(5, false);

    traceFile.open("trace.txt");

    dfs(1, graph);

    traceFile.close();

    cout << "DFS trace generated!" << endl;

    return 0;
}
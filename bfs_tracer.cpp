#include <iostream>
#include <fstream>
#include <vector>
#include <queue>

using namespace std;

ofstream traceFile;

void bfs(int start, vector<vector<int>>& graph)
{
    vector<bool> visited(graph.size(), false);
    queue<int> q;

    q.push(start);
    visited[start] = true;

    while(!q.empty())
    {
        int node = q.front();
        q.pop();

        traceFile << node << " ";

        for(int neighbor : graph[node])
        {
            if(!visited[neighbor])
            {
                visited[neighbor] = true;
                q.push(neighbor);
            }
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

    traceFile.open("trace.txt");

    bfs(1, graph);

    traceFile.close();

    cout << "BFS trace generated!" << endl;

    return 0;
}
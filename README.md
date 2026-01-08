#include <iostream>
#include <vector>
#include <list>
#include <stdexcept>

//---------------- 1. 前向声明 ----------------
class Graph;

//---------------- 2. 边节点（结构体） ----------------
struct EdgeNode
{
    int adjvex;          // 这条边指向的顶点下标
    int weight;          // 边权，无权图可恒为 1
    EdgeNode* next;      // 指向下一条依附同一个顶点的边

    EdgeNode(int v, int w = 1) : adjvex(v), weight(w), next(nullptr) {}
};

//---------------- 3. 顶点节点（结构体） ----------------
struct VertexNode
{
    int data;            // 顶点保存的“值”，可与下标相同，也可不同
    EdgeNode* firstEdge; // 指向第一条依附该顶点的边
    explicit VertexNode(int d = 0) : data(d), firstEdge(nullptr) {}
};

//---------------- 4. 图本身（类） ----------------
class Graph
{
private:
    std::vector<VertexNode> adjList; // 邻接表本体
    int numV;                        // 顶点数
    int numE;                        // 边数
    bool directed;                   // 有向/无向标志

    // 内部工具：检查下标越界
    void checkIndex(int v) const
    {
        if (v < 0 || v >= numV)
            throw std::out_of_range("vertex index out of range");
    }

public:
    // 构造：n 个顶点，默认无向
    explicit Graph(int n, bool dir = false)
        : numV(n), numE(0), directed(dir)
    {
        adjList.reserve(n);
        for (int i = 0; i < n; ++i)
            adjList.emplace_back(i); // data 用 0..n-1
    }

    // 析构：手动释放所有边节点
    ~Graph()
    {
        for (auto& vn : adjList)
        {
            EdgeNode* p = vn.firstEdge;
            while (p)
            {
                EdgeNode* tmp = p;
                p = p->next;
                delete tmp;
            }
        }
    }

    // 禁止拷贝（指针成员浅拷贝会炸）
    Graph(const Graph&) = delete;
    Graph& operator=(const Graph&) = delete;

    // 允许移动（C++11 起）
    Graph(Graph&&) noexcept = default;
    Graph& operator=(Graph&&) noexcept = default;

    // 基本操作
    int vertexCount() const { return numV; }
    int edgeCount()   const { return numE; }
    bool isDirected() const { return directed; }

    // 加边：u->v（有向）或 u-v（无向）
    void addEdge(int u, int v, int w = 1)
    {
        checkIndex(u);
        checkIndex(v);
        // 头插法：O(1)
        EdgeNode* e = new EdgeNode(v, w);
        e->next = adjList[u].firstEdge;
        adjList[u].firstEdge = e;
        ++numE;

        if (!directed && u != v) // 无向图再加反向边
        {
            EdgeNode* re = new EdgeNode(u, w);
            re->next = adjList[v].firstEdge;
            adjList[v].firstEdge = re;
        }
    }

    // 打印邻接表（调试神器）
    void print() const
    {
        std::cout << "------ Adjacency List ------\n";
        for (int i = 0; i < numV; ++i)
        {
            std::cout << "Vertex " << i << '(' << adjList[i].data << ')';
            EdgeNode* p = adjList[i].firstEdge;
            while (p)
            {
                std::cout << " -> " << p->adjvex
                          << '[' << p->weight << ']';
                p = p->next;
            }
            std::cout << " /\n";
        }
    }

    // 获取指定顶点的所有邻接点（返回 vector 方便遍历）
    std::vector<int> neighbors(int v) const
    {
        checkIndex(v);
        std::vector<int> res;
        for (EdgeNode* p = adjList[v].firstEdge; p; p = p->next)
            res.push_back(p->adjvex);
        return res;
    }
};

//---------------- 5. 简单测试 ----------------
int main()
{
    Graph g(5, false);        // 5 个顶点的无向图
    g.addEdge(0, 1, 3);
    g.addEdge(0, 2);
    g.addEdge(1, 2, 5);
    g.addEdge(2, 3);
    g.addEdge(3, 4, 8);
    g.print();

    std::cout << "\nNeighbors of 2: ";
    for (int v : g.neighbors(2))
        std::cout << v << ' ';
    std::cout << '\n';
    return 0;
}

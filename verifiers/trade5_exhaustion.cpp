// Verify local optimality of the 202-triangle packing up to k-for-(k+1) trades (k <= 5).
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <iostream>
#include <set>
#include <unordered_map>
#include <vector>

constexpr int N = 99;
constexpr int MAX_LINES = 232;
using Mask = std::bitset<MAX_LINES>;
using Tri = std::array<int, 3>;
using Graph = std::array<std::bitset<N>, N>;
using Key = std::uint64_t;

Key pack_ids(const std::vector<int>& ids) {
    Key key = 0;
    for (int id : ids) key = (key << 8) | static_cast<Key>(id + 1);
    return key;
}

void set_triangle(Graph& g, const Tri& tri, bool val) {
    for (int x : tri)
        for (int y : tri)
            if (x != y) g[x].set(y, val);
}

bool can_add(const Graph& g, const Tri& tri) {
    for (int x : tri) {
        for (int y : tri) {
            if (x == y) continue;
            if (g[x][y] || (g[x] & g[y]).any()) return false;
            for (int z = 0; z < N; ++z) {
                if (g[y][z] && static_cast<int>((g[z] & g[x]).count()) >= 2 - static_cast<int>(g[x][z]))
                    return false;
            }
        }
    }
    return true;
}

bool find_extension(Graph& g, const std::vector<Tri>& opts, int start, int need) {
    if (need == 0) return true;
    int last = static_cast<int>(opts.size()) - need;
    for (int i = start; i <= last; ++i) {
        if (!can_add(g, opts[i])) continue;
        set_triangle(g, opts[i], true);
        if (find_extension(g, opts, i + 1, need - 1)) return true;
        set_triangle(g, opts[i], false);
    }
    return false;
}

struct BlockerProbe {
    int limit;
    int owner[N][N];
    Graph base{}, graph{};
    bool added[N][N]{};
    std::vector<std::vector<int>> clauses;
    std::set<std::vector<int>> hits;

    explicit BlockerProbe(int rank_limit) : limit(rank_limit) {
        for (auto& row : owner) std::fill(row, row + N, -1);
    }

    void add_witness(int x, int y, const std::vector<int>& mid, bool central) {
        std::vector<int> cl;
        if (central && !added[x][y]) cl.push_back(owner[x][y]);
        for (int z : mid) {
            if (!added[x][z]) cl.push_back(owner[x][z]);
            if (!added[y][z]) cl.push_back(owner[y][z]);
        }
        std::sort(cl.begin(), cl.end());
        cl.erase(std::unique(cl.begin(), cl.end()), cl.end());
        clauses.push_back(std::move(cl));
    }

    void search_hits(Mask mask, std::vector<int>& chosen) {
        for (const auto& cl : clauses) {
            if (std::any_of(cl.begin(), cl.end(), [&](int v) { return mask[v]; })) continue;
            if (static_cast<int>(chosen.size()) == limit) return;
            for (int v : cl) {
                chosen.push_back(v);
                mask.set(v);
                search_hits(mask, chosen);
                mask.reset(v);
                chosen.pop_back();
            }
            return;
        }
        Mask essential;
        for (const auto& cl : clauses) {
            int cnt = 0, lone = -1;
            for (int v : cl)
                if (mask[v]) { ++cnt; lone = v; }
            if (cnt == 1) essential.set(lone);
        }
        if (essential != mask) return;
        auto key = chosen;
        std::sort(key.begin(), key.end());
        hits.insert(std::move(key));
    }

    void examine(const Tri& tri) {
        bool inside[N]{};
        for (int x : tri) { inside[x] = true; graph[x] = base[x]; }
        for (int x : tri)
            for (int y : tri)
                if (x != y) { graph[x].set(y); added[x][y] = true; }
        clauses.clear();
        hits.clear();
        for (int x : tri) {
            for (int y = 0; y < N; ++y) {
                if (x == y || (inside[y] && y < x)) continue;
                auto common = graph[x] & graph[y];
                int c = static_cast<int>(common.count());
                if (c < 3 && (!graph[x][y] || c < 2)) continue;
                std::vector<int> verts;
                for (int z = 0; z < N; ++z)
                    if (common[z]) verts.push_back(z);
                for (int i = 0; i < c; ++i) {
                    for (int j = i + 1; j < c; ++j) {
                        if (graph[x][y]) add_witness(x, y, {verts[i], verts[j]}, true);
                        for (int k = j + 1; k < c; ++k)
                            add_witness(x, y, {verts[i], verts[j], verts[k]}, false);
                    }
                }
            }
        }
        std::sort(clauses.begin(), clauses.end(), [](const auto& a, const auto& b) {
            return a.size() == b.size() ? a < b : a.size() < b.size();
        });
        clauses.erase(std::unique(clauses.begin(), clauses.end()), clauses.end());
        std::vector<int> chosen;
        search_hits({}, chosen);
        for (int x : tri) {
            graph[x] = base[x];
            for (int y : tri) added[x][y] = false;
        }
    }
};

std::vector<Key> check_4_trades(
    const BlockerProbe& probe,
    const std::vector<Tri>& old,
    const std::unordered_map<Key, std::vector<int>>& hit_map,
    const std::vector<std::vector<int>>& threes,
    const std::vector<std::vector<int>>& fours,
    std::vector<std::vector<int>>& fives,
    int max_rank,
    std::size_t& dom4_out
) {
    std::vector<Key> cand4;
    for (const auto& ids : fours) cand4.push_back(pack_ids(ids));
    for (size_t i = 0; i < threes.size(); ++i) {
        for (size_t j = i + 1; j < threes.size(); ++j) {
            std::vector<int> u;
            std::set_union(threes[i].begin(), threes[i].end(), threes[j].begin(), threes[j].end(), std::back_inserter(u));
            if (u.size() == 4) cand4.push_back(pack_ids(u));
            else if (u.size() == 5 && max_rank >= 5) fives.push_back(u);
        }
    }
    std::sort(cand4.begin(), cand4.end());
    cand4.erase(std::unique(cand4.begin(), cand4.end()), cand4.end());
    dom4_out = 0;
    for (Key key : cand4) {
        std::array<int, 4> ids{};
        Key tmp = key;
        for (int i = 3; i >= 0; --i) { ids[i] = static_cast<int>(tmp & 255) - 1; tmp >>= 8; }
        std::vector<int> ts;
        for (int s = 1; s < 16; ++s) {
            if (__builtin_popcount(s) < 3) continue;
            Key sub = 0;
            for (int i = 0; i < 4; ++i) if (s & (1 << i)) sub = (sub << 8) | static_cast<Key>(ids[i] + 1);
            auto it = hit_map.find(sub);
            if (it != hit_map.end()) ts.insert(ts.end(), it->second.begin(), it->second.end());
        }
        std::sort(ts.begin(), ts.end());
        ts.erase(std::unique(ts.begin(), ts.end()), ts.end());
        if (ts.size() < 5) continue;
        ++dom4_out;
        Graph g = probe.base;
        for (int id : ids) set_triangle(g, old[id], false);
        std::vector<Tri> opts;
        for (int code : ts) opts.push_back({code / 10000, code / 100 % 100, code % 100});
        if (find_extension(g, opts, 0, 5)) std::exit(5);
    }
    return cand4;
}

int check_5_trades(
    const BlockerProbe& probe,
    const std::vector<Tri>& old,
    const std::unordered_map<Key, std::vector<int>>& hit_map,
    const std::vector<Key>& cand4,
    const std::vector<std::vector<int>>& fives,
    int count
) {
    std::vector<Key> cand5;
    for (const auto& ids : fives) cand5.push_back(pack_ids(ids));
    for (Key k4 : cand4) {
        std::vector<int> ids(4);
        Key tmp = k4;
        for (int i = 3; i >= 0; --i) { ids[i] = static_cast<int>(tmp & 255) - 1; tmp >>= 8; }
        for (int v = 0; v < count; ++v) {
            if (std::binary_search(ids.begin(), ids.end(), v)) continue;
            auto copy = ids;
            copy.insert(std::lower_bound(copy.begin(), copy.end(), v), v);
            cand5.push_back(pack_ids(copy));
        }
    }
    std::sort(cand5.begin(), cand5.end());
    cand5.erase(std::unique(cand5.begin(), cand5.end()), cand5.end());
    std::size_t dom5 = 0;
    for (Key key : cand5) {
        std::array<int, 5> ids{};
        Key tmp = key;
        for (int i = 4; i >= 0; --i) { ids[i] = static_cast<int>(tmp & 255) - 1; tmp >>= 8; }
        std::vector<int> ts;
        for (int s = 1; s < 32; ++s) {
            if (__builtin_popcount(s) < 3) continue;
            Key sub = 0;
            for (int i = 0; i < 5; ++i) if (s & (1 << i)) sub = (sub << 8) | static_cast<Key>(ids[i] + 1);
            auto it = hit_map.find(sub);
            if (it != hit_map.end()) ts.insert(ts.end(), it->second.begin(), it->second.end());
        }
        if (ts.size() < 6) continue;
        std::sort(ts.begin(), ts.end());
        ts.erase(std::unique(ts.begin(), ts.end()), ts.end());
        if (ts.size() < 6) continue;
        ++dom5;
        Graph g = probe.base;
        for (int id : ids) set_triangle(g, old[id], false);
        std::vector<Tri> opts;
        for (int code : ts) opts.push_back({code / 10000, code / 100 % 100, code % 100});
        if (find_extension(g, opts, 0, 6)) return 6;
    }
    std::cout << "rank<=5 cand5=" << cand5.size() << " dom5=" << dom5 << " trades=0\n";
    return 0;
}

int main(int argc, char** argv) {
    if (argc != 2) return 2;
    int max_rank = std::stoi(argv[1]);
    int count = 0;
    if (!(std::cin >> count) || count <= 0 || count >= MAX_LINES) return 2;
    BlockerProbe probe(max_rank);
    std::vector<Tri> old(count);
    std::set<Tri> old_set;
    for (int id = 0; id < count; ++id) {
        if (!(std::cin >> old[id][0] >> old[id][1] >> old[id][2])) return 2;
        std::sort(old[id].begin(), old[id].end());
        old_set.insert(old[id]);
        for (int x : old[id])
            for (int y : old[id])
                if (x != y) {
                    if (probe.owner[x][y] != -1) return 2;
                    probe.owner[x][y] = id;
                    probe.base[x].set(y);
                }
    }
    probe.graph = probe.base;

    std::unordered_map<Key, std::vector<int>> hit_map;
    std::vector<std::vector<int>> threes, fours, fives;
    for (int a = 0; a < N; ++a) {
        for (int b = a + 1; b < N; ++b) {
            for (int c = b + 1; c < N; ++c) {
                Tri tri{a, b, c};
                if (old_set.count(tri)) continue;
                probe.examine(tri);
                int code = 10000 * a + 100 * b + c;
                for (const auto& ids : probe.hits) {
                    if (ids.size() < 3) return 3;
                    Key k = pack_ids(ids);
                    if (!hit_map.count(k)) {
                        if (ids.size() == 3) threes.push_back(ids);
                        else if (ids.size() == 4) fours.push_back(ids);
                        else if (ids.size() == 5) fives.push_back(ids);
                    }
                    hit_map[k].push_back(code);
                }
            }
        }
    }
    for (const auto& t3 : threes)
        if (static_cast<int>(hit_map[pack_ids(t3)].size()) >= 4) return 4;

    if (max_rank <= 3) {
        std::cout << "rank<=3 blockers=" << threes.size() << " trades=0\n";
        return 0;
    }

    std::size_t dom4 = 0;
    auto cand4 = check_4_trades(probe, old, hit_map, threes, fours, fives, max_rank, dom4);
    if (max_rank == 4) {
        std::cout << "rank<=4 cand4=" << cand4.size() << " dom4=" << dom4 << " trades=0\n";
        return 0;
    }
    return check_5_trades(probe, old, hit_map, cand4, fives, count);
}

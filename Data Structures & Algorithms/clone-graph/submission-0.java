/*
// Definition for a Node.
class Node {
    public int val;
    public List<Node> neighbors;
    public Node() {
        val = 0;
        neighbors = new ArrayList<Node>();
    }
    public Node(int _val) {
        val = _val;
        neighbors = new ArrayList<Node>();
    }
    public Node(int _val, ArrayList<Node> _neighbors) {
        val = _val;
        neighbors = _neighbors;
    }
}
*/



class Solution {
    private Map<Node, Node> cloned = new HashMap<>();

    public Node cloneGraph(Node node) {
        if (node == null) {
            return null;
        }

        // If already cloned, return the existing copy to prevent cycles/re-cloning
        if (cloned.containsKey(node)) {
            return cloned.get(node);
        }

        // Create the clone and register it immediately before recursing on neighbors
        Node copy = new Node(node.val);
        cloned.put(node, copy);

        // Recursively clone neighbors and link them to the new node
        for (Node neighbor : node.neighbors) {
            copy.neighbors.add(cloneGraph(neighbor));
        }

        return copy;
    }
}
-- =========================================
-- Directed Acyclic Graph Model
-- =========================================

-- Graph nodes
sig Node {

    -- Directed edge relation
    edge: Node -> Node
}

-- Facts about graph behavior
fact {

    -- Example join operation
    edge.Node
}

-- Predicate checking reachability
pred reachable {

    -- Transitive closure
    ^edge
}

-- Predicate testing unions/intersections
pred graphOps {

    edge + edge
    edge & edge
}
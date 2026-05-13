-- =========================================
-- Address Book Model
-- =========================================

-- People in the address book
sig Person {}

-- Addresses that belong to people
sig Address {}

-- Address book relation
sig Book {

    -- A person may map to one or more addresses
    entries: Person -> Address
}

-- Facts about the system
fact {

    -- Example relational expression
    Person + Address
}

-- Predicate to test joins
pred validBook {

    -- Dot join example
    entries.Person
}

-- Predicate using transitive closure
pred reachable {

    -- Example closure operation
    ^entries
}
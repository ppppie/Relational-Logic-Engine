-- =========================================
-- File System Model
-- =========================================

-- File objects
sig File {}

-- Folder objects
sig Folder {

    -- Folder contains files
    contains: Folder -> File
}

-- Root directory
sig Root extends Folder {}

-- Facts about the file system
fact {

    -- Union example
    Folder + File

    -- Difference example
    Folder - Root
}

-- Predicate testing joins
pred validStructure {

    contains.File
}

-- Predicate testing closure
pred recursiveFolders {

    ^contains
}
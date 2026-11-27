#Molecular wight calculator

#Atomic mass
atomic_masses = {
    "O": 15.999,
    "C": 12.001,
    "N": 14.007,
    "H": 1.008,
    "S": 32.06,
    "Cl": 35.45,
}

#collect compound information
compound_name = input("Enter compound name: ")

#store number of atoms
molecular_formula = {}

#get the number of different elements
number_of_elements = int(input("How many different elements are in this compound: "))

for i in range(number_of_elements):
    element = input("Enter element symbol: ")
    atoms = int(input(f"Enter number of {element} atoms: "))

    molecular_formula[element] = atoms
#calculate molecular weight
    molecular_weight = 0

    for element, atoms in molecular_formula.items():
        molecular_weight += atomic_masses[element] * atoms

#display results
print(f"\nCompound: {compound_name}")
print(f"Molecular weight: {molecular_weight:.3f} g/mol")
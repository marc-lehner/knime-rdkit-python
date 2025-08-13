import logging
import pandas as pd
from rdkit import Chem
from rdkit.Chem import rdMolDescriptors
import knime_extension as knext
from knime.types.chemistry import to_rdkit_series, is_molecule
from src.utils import category
LOGGER = logging.getLogger(__name__)

@knext.node(name="Get Molecular Formula", node_type=knext.NodeType.LEARNER, icon_path="new_rdkit_nodes/chem.png", category=category)
@knext.input_table(name="Input Data", description="Input table containing SMILES")
@knext.output_table(name="Output Data", description="Input table appended with a column containing the molecular formula")
class MolFormula(knext.PythonNode):
    """
    This node returns the molecular formula from SMILES in an appended column.
    """

    molecule_column = knext.ColumnParameter(label="Select the column containing SMILES", description="Choose the column from the input table containing the SMILES", column_filter=is_molecule)

    def configure(self, configure_context, input_schema_1):
        return input_schema_1.append(knext.Column(knext.string(), "MolFormula"))
 
 
    def execute(self, exec_context, input_1):
        input_1_pandas = input_1.to_pandas()    
        mols = to_rdkit_series(input_1_pandas[self.molecule_column])

        MolFormula = []
        for x in mols: 
            if x is None: 
                MolFormula.append(None)
            else:  
                MolFormula.append(rdMolDescriptors.CalcMolFormula(x))

        input_1_pandas['MolFormula'] = MolFormula
        return knext.Table.from_pandas(input_1_pandas)

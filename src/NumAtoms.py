import logging
import knime.extension as knext
from knime.types.chemistry import to_rdkit_series, is_molecule
import pandas as pd
import numpy as np
from src.utils import category
LOGGER = logging.getLogger(__name__)


@knext.node(name="Get Number of Atoms", node_type=knext.NodeType.LEARNER, icon_path="icon.png", category=category)
@knext.input_table(name="Input Data", description="Input table containing SMILES")
@knext.output_table(name="Output Data", description="Input table appended with a column containing the number of atoms")
class AtomNode:
    """
    This node calculates the number of atoms from molecules and appends a column.
    """

    molecule_column = knext.ColumnParameter(label="Select the column containing molecules", description="Choose the column from the input table containing the molecules", column_filter=is_molecule)

    def configure(self, configure_context, input_schema_1):
        return input_schema_1.append(knext.Column(knext.int32(), "NumAtoms"))
 
 
    def execute(self, exec_context, input_1):    
        input_1_pandas = input_1.to_pandas() 

        mols = to_rdkit_series(input_1_pandas[self.molecule_column])

        NumAtoms = mols.map(lambda x: x.GetNumAtoms() if x is not None else 0)

        input_1_pandas['NumAtoms'] = pd.Series(NumAtoms, dtype=np.int32, index=input_1_pandas.index)
        return knext.Table.from_pandas(input_1_pandas)

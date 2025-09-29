import qiskit
print(qiskit.__version__)

from qiskit_ibm_runtime import QiskitRuntimeService

service = QiskitRuntimeService(channel= "ibm_quantum",
								token = '0d8732658305b2646b503fce06de7b8f247de79af2168a01dfa915978ad48a7e602e5631e540fbcdb7253d17cbb9ba648f682df89cf270ade0b5d606b09d2f7c')
QiskitRuntimeService.save_account(channel= "ibm_quantum",
								token = '0d8732658305b2646b503fce06de7b8f247de79af2168a01dfa915978ad48a7e602e5631e540fbcdb7253d17cbb9ba648f682df89cf270ade0b5d606b09d2f7c')

from typing import Tuple



class NodeToNodeQueue:
	def __init__(self):
		self.queue = []

	def enqueue(self, message: str):
		self.queue.append(message)

	def dequeue(self) -> str:
		if self.queue:
			return self.queue.pop(0)
		else:
			return "Queue is empty."


class Network:
	"""
	Contains all nodes in the network and manages their connections.
	Mainly for the main controller to use and monitor the network.
	"""
	def __init__(self):
		self.nodes = []
		self.node_connections = {}
		self.nodes_waiting_for_connection = []

	def add_node(self, nodeId: int):
		self.nodes.append(nodeId)
		self.node_connections[nodeId] = [Connection(self, nodeId, otherId) for otherId in self.nodes if otherId != nodeId]

	def delete_node(self, nodeId: int):
		self.nodes.remove(nodeId)

	def kill_connection(self, nodeId1: int, nodeId2: int):
		print(f"Connection between {nodeId1} and {nodeId2} has been killed.")

	def send(self, fromNodeId: int, toNodeId: int, message: str):
		if fromNodeId in self.nodes and toNodeId in self.nodes:
			print(f"Message from {fromNodeId} to {toNodeId}: {message}")
		else:
			print("One or both nodes not found in the network.")

	def recv(self, receivingNodeId: int, fromNodeId: int) -> str:
		if receivingNodeId in self.nodes:
			return f"Message received at {receivingNodeId} from {fromNodeId}"
		else:
			return "Receiving node not found in the network."

class TransmitConnection:
	"""
	When ever two nodes get connected, both get a Connection object
	between them to manage their connection.
	"""
	def __init__(self, myNodeId: int, otherNodeId: int, sendQueue: NodeToNodeQueue):
		self.myNodeId = myNodeId
		self.otherNodeId = otherNodeId
		self.sendQueue = sendQueue

	def send(self, message: str):
		self.sendQueue.enqueue(message)

class ReceiveConnection:
	"""
	When ever two nodes get connected, both get a Connection object
	between them to manage their connection.
	"""
	def __init__(self, myNodeId: int, otherNodeId: int, recvQueue: NodeToNodeQueue):
		self.myNodeId = myNodeId
		self.otherNodeId = otherNodeId
		self.recvQueue = recvQueue

	def recv(self) -> str:
		return self.recvQueue.dequeue()

def create_connection_(fromNodeId: int, toNodeId: int) -> Tuple[TransmitConnection, ReceiveConnection]:
	"""
	Creates a unidirectional connection between two nodes.
	"""
	sendQueueAtoB = NodeToNodeQueue()
	return (TransmitConnection(fromNodeId, toNodeId, sendQueueAtoB), ReceiveConnection(toNodeId, fromNodeId, sendQueueAtoB))


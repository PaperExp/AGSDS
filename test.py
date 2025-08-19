from scheme.agsds import agsds_server, agsds_client

server = agsds_server()
client = agsds_client(server)
idxs = []
for i in range(100):
    idxs.append(i)
for i in range(30):
    server.index_idc[i] = 1
print(client.upload(idxs))
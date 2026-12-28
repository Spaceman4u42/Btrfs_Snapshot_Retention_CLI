def main():
 import os,json
 print(json.dumps(dict(tool='Btrfs_Snapshot_Retention_CLI',load=os.getloadavg())))
if __name__=="__main__": main()

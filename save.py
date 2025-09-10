from ftplib import FTP
from pathlib import Path
import pandas as pd
import os

def download_argo_files(n_files=10, float_list_file="indian_ocean_floats.txt", local_base_dir="indian_ocean_data"):
    """
    Download n files from the indian_ocean_floats.txt file from Argo FTP server.
    
    Parameters:
    - n_files: Number of files to download (default: 10)
    - float_list_file: Path to the file containing list of float files (default: "indian_ocean_floats.txt")
    - local_base_dir: Local directory to save downloaded files (default: "indian_ocean_data")
    
    Returns:
    - List of successfully downloaded files
    """
    
    # Read the list of files
    try:
        df = pd.read_csv(float_list_file)
        file_list = df['file'].tolist()
        print(f"Found {len(file_list)} files in {float_list_file}")
    except Exception as e:
        print(f"Error reading {float_list_file}: {e}")
        return []
    
    # Limit to n_files
    files_to_download = file_list[:n_files]
    print(f"Will download {len(files_to_download)} files")
    
    downloaded_files = []
    failed_files = []
    
    try:
        # Connect to FTP
        print("Connecting to Argo FTP server...")
        ftp = FTP("ftp.ifremer.fr")
        ftp.login()  # anonymous login
        print("Connected successfully!")
        
        # Navigate to the base directory
        base_remote_dir = "/ifremer/argo/dac"
        ftp.cwd(base_remote_dir)
        
        for i, file_path in enumerate(files_to_download, 1):
            try:
                print(f"Downloading {i}/{len(files_to_download)}: {file_path}")
                
                # Create local directory structure
                local_file_path = Path(local_base_dir) / file_path
                local_file_path.parent.mkdir(parents=True, exist_ok=True)
                
                # Download the file
                with open(local_file_path, "wb") as f:
                    ftp.retrbinary(f"RETR {file_path}", f.write)
                
                downloaded_files.append(str(local_file_path))
                print(f"✓ Downloaded: {local_file_path}")
                
            except Exception as e:
                print(f"✗ Failed to download {file_path}: {e}")
                failed_files.append(file_path)
                continue
        
        ftp.quit()
        print("FTP connection closed.")
        
    except Exception as e:
        print(f"FTP connection error: {e}")
        return downloaded_files
    
    # Summary
    print(f"\nDownload Summary:")
    print(f"Successfully downloaded: {len(downloaded_files)} files")
    print(f"Failed downloads: {len(failed_files)} files")
    
    if failed_files:
        print("Failed files:")
        for failed_file in failed_files:
            print(f"  - {failed_file}")
    
    return downloaded_files

# Example usage
if __name__ == "__main__":
    # Download first 5 files as a test
    downloaded = download_argo_files(n_files=5)
    print(f"\nDownloaded files saved to:")
    for file_path in downloaded:
        print(f"  {file_path}")

# Additional utility functions
def download_specific_files(file_indices, float_list_file="indian_ocean_floats.txt", local_base_dir="indian_ocean_data"):
    """
    Download specific files by their index numbers from the list.
    
    Parameters:
    - file_indices: List of indices (0-based) of files to download
    - float_list_file: Path to the file containing list of float files
    - local_base_dir: Local directory to save downloaded files
    """
    df = pd.read_csv(float_list_file)
    file_list = df['file'].tolist()
    
    selected_files = [file_list[i] for i in file_indices if i < len(file_list)]
    
    # Use the main download function with the selected files
    return download_files_from_list(selected_files, local_base_dir)

def download_files_from_list(file_paths, local_base_dir="indian_ocean_data"):
    """
    Download files from a custom list of file paths.
    
    Parameters:
    - file_paths: List of file paths to download
    - local_base_dir: Local directory to save downloaded files
    """
    downloaded_files = []
    failed_files = []
    
    try:
        ftp = FTP("ftp.ifremer.fr")
        ftp.login()
        ftp.cwd("/ifremer/argo/dac")
        
        for i, file_path in enumerate(file_paths, 1):
            try:
                print(f"Downloading {i}/{len(file_paths)}: {file_path}")
                local_file_path = Path(local_base_dir) / file_path
                local_file_path.parent.mkdir(parents=True, exist_ok=True)
                
                with open(local_file_path, "wb") as f:
                    ftp.retrbinary(f"RETR {file_path}", f.write)
                
                downloaded_files.append(str(local_file_path))
                print(f"✓ Downloaded: {local_file_path}")
                
            except Exception as e:
                print(f"✗ Failed to download {file_path}: {e}")
                failed_files.append(file_path)
        
        ftp.quit()
        
    except Exception as e:
        print(f"FTP connection error: {e}")
    
    return downloaded_files


from utilities.gradio_ui import GradioUI

def main():
    print("=" * 60, flush=True)
    print("NEUROEVOLUTION PREDATOR-PREY ECOSYSTEM", flush=True)
    print("=" * 60, flush=True)
    print(flush=True)
    print("Initializing simulation...", flush=True)
    print("- Biology module: Loaded", flush=True)
    print("- Engine module: Loaded", flush=True)
    print("- Utilities module: Loaded", flush=True)
    print(flush=True)
    print("Launching Gradio interface...", flush=True)
    print(flush=True)
    print("=" * 60, flush=True)
    
    # Launch the Gradio interface
    ui = GradioUI()
    app_info = ui.launch()
    
    # Print the actual URL
    if app_info:
        local_url = app_info[1]  # app_info returns (app, local_url, share_url)
        print(flush=True)
        print("=" * 60, flush=True)
        print(f"SERVER RUNNING!", flush=True)
        print(f"Access the UI at: {local_url}", flush=True)
        print("Press CTRL+C to stop the server", flush=True)
        print("Link is active ONLY while this program is running", flush=True)
        print("=" * 60, flush=True)

if __name__ == "__main__":
    main()

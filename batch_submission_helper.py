import json
from datetime import datetime

# Read SRR accessions
with open('Mao_Paper.txt', 'r') as f:
    srr_list = [line.strip() for line in f if line.strip()]

# Configuration
batch_size = 10  # Adjust this based on how many you want to do at once
completed_file = 'submission_progress.json'

# Load progress if exists
try:
    with open(completed_file, 'r') as f:
        progress = json.load(f)
        completed_batches = progress.get('completed_batches', [])
        completed_samples = progress.get('completed_samples', [])
except FileNotFoundError:
    completed_batches = []
    completed_samples = []

# Filter out already completed samples
remaining_samples = [srr for srr in srr_list if srr not in completed_samples]

# Split into batches
batches = [remaining_samples[i:i + batch_size] for i in range(0, len(remaining_samples), batch_size)]

print("="*70)
print("BV-BRC METAGENOMIC BINNING - BATCH SUBMISSION HELPER")
print("="*70)
print(f"\nTotal samples: {len(srr_list)}")
print(f"Completed: {len(completed_samples)}")
print(f"Remaining: {len(remaining_samples)}")
print(f"Number of batches: {len(batches)}")
print("\n" + "="*70)

if not remaining_samples:
    print("\n🎉 All samples have been submitted!")
    exit()

for batch_num, batch in enumerate(batches, len(completed_batches) + 1):
    print(f"\n{'='*70}")
    print(f"BATCH {batch_num} of {len(batches) + len(completed_batches)}")
    print(f"{'='*70}")
    print(f"Samples in this batch: {len(batch)}\n")
    
    # Display in a easy-to-copy format
    print("Copy these SRR numbers (one at a time) to BV-BRC:")
    print("-" * 70)
    for i, srr in enumerate(batch, 1):
        print(f"{i:2d}. {srr}")
    
    print("\n" + "-" * 70)
    print("\nINSTRUCTIONS:")
    print("1. Go to: https://www.bv-brc.org/app/MetagenomeBinning")
    print("2. For each SRR above:")
    print("   - Paste the SRR number in the 'SRA RUN ACCESSION' field")
    print("   - Configure parameters (recipe: auto, organisms: both)")
    print("   - Set Output Name to: MetaBin_[SRR_NUMBER]")
    print("   - Set Genome Group to: GenomeGroup_[SRR_NUMBER]")
    print("   - Click Submit")
    print("3. When all samples in this batch are submitted, type 'done' and press Enter")
    print("   (Type 'skip' to skip this batch, 'quit' to exit)\n")
    
    while True:
        response = input("Enter command (done/skip/quit): ").strip().lower()
        
        if response == 'done':
            # Mark batch as complete
            completed_batches.append(batch_num)
            completed_samples.extend(batch)
            
            # Save progress
            progress = {
                'completed_batches': completed_batches,
                'completed_samples': completed_samples,
                'last_updated': datetime.now().isoformat()
            }
            with open(completed_file, 'w') as f:
                json.dump(progress, f, indent=2)
            
            print(f"\n✓ Batch {batch_num} marked as complete!")
            print(f"Progress saved. {len(completed_samples)}/{len(srr_list)} samples completed.\n")
            break
            
        elif response == 'skip':
            print(f"\nSkipping batch {batch_num}. Moving to next batch...\n")
            break
            
        elif response == 'quit':
            print("\nExiting. Progress has been saved.")
            print(f"You can resume by running this script again.\n")
            exit()
            
        else:
            print("Invalid command. Please enter 'done', 'skip', or 'quit'.")

print("\n" + "="*70)
print("🎉 ALL BATCHES COMPLETE!")
print("="*70)
print(f"Total samples submitted: {len(completed_samples)}/{len(srr_list)}")
print("\nYou can now check your BV-BRC workspace for the running jobs.")
print("="*70)
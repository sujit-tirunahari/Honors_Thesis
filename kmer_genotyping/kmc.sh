# I installed kmc via conda
conda activate kmc
# You only need the command below if you are running this on a Mac
ulimit -n 2048

# set up initial kmer DBs from haplotype specific assembly FASTA files
# You only need to do this once
# You need to make a temp dir somewhere and then give the path to it in the command below:
kmc -k21 -fm -ci1 -cx1 MullerD.hap1.fasta db_hap1 ~/Downloads/tmp/
kmc -k21 -fm -ci1 -cx1 MullerD.hap2.fasta db_hap2 ~/Downloads/tmp/

# These commands make three databases: hap1-unique kmers, hap2-unique kmers, and shared kmers
kmc_tools simple db_hap1 db_hap2 kmers_subtract db_unique_in_1
kmc_tools simple db_hap2 db_hap1 kmers_subtract db_unique_in_2
kmc_tools simple db_hap1 db_hap2 intersect db_shared_kmers

# You need to dump the DBs to plain text for use below
kmc_tools transform db_unique_in_1 dump db_unique_in_1.txt
kmc_tools transform db_unique_in_2 dump db_unique_in_2.txt
kmc_tools transform db_shared_kmers dump db_shared_kmers.txt

# The commands below should be run for each set of read pairs
# Using a variable here to make it easy to change the ID
id=L4

# kmc needs a list of the two fastq files (R1 & R2) in a separate text file
ls $id*.fq.gz > $id.txt

# The @ symbol tells kmc that you are providing a list of input fastq files
# This commands finds all the kmers in the input fastq files
kmc -k21 -fq @$id.txt db_$id\_illumina ~/Downloads/tmp/

# These commands intersect the different Muller D kmer DBs with the Illumina kmer DB
kmc_tools simple db_unique_in_1 db_$id\_illumina intersect db_$id\_hap1 -ocright
kmc_tools simple db_unique_in_2 db_$id\_illumina intersect db_$id\_hap2 -ocright
kmc_tools simple db_shared_kmers db_$id\_illumina intersect db_$id\_shared -ocright

# Dump the intersections to plain text
kmc_tools transform db_$id\_hap2 dump db_$id\_hap2.txt
kmc_tools transform db_$id\_hap1 dump db_$id\_hap1.txt
kmc_tools transform db_$id\_shared dump db_$id\_shared.txt

# kmc does not report kmers that are in a Muller D DB but missing in the illumina DB.
# We need to report these with a count of zero.
python fill_zero_kmers.py db_unique_in_1.txt db_$id\_hap1.txt $id\_hap1_kmer_counts.tsv
python fill_zero_kmers.py db_unique_in_2.txt db_$id\_hap2.txt $id\_hap2_kmer_counts.tsv
python fill_zero_kmers.py db_shared_kmers.txt db_$id\_shared.txt $id\_shared_kmer_counts.tsv

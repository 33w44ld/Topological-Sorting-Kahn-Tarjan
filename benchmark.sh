#!/bin/bash
blue=$(tput setaf 4)
gray=$(tput setaf 7)
green=$(tput setaf 2)
teal=$(tput setaf 6)
normal=$(tput sgr0)

for representation in "test_data/representations/"*; do
    for routine in "test_data/routines/"*; do
        for benchmark_file in "test_data/benchmark/generate."*; do 
            instance_size=${benchmark_file##*.}
            
            #Initial log - before program completion
            tmpLogFile=$(mktemp) 
            cat > $tmpLogFile <<EOF
$normal============================[INSTANCE SIZE $instance_size]============================$green
Running the $routine benchmark for $representation. 
$normal============================[Input]============================$gray
$(cat $benchmark_file $representation $routine <(echo exit))
$normal============================[Program Output]===================$teal 

EOF
            printf "$(more $tmpLogFile)" 
            tmpFile=$(mktemp) 
            
            # Wskazanie na Twój program w tym samym folderze
            run_project="./program --generate"
            
            # Uruchomienie z mierzeniem czasu
            result=$(/usr/bin/time -f "%S|%M" $run_project < <(cat $benchmark_file $representation $routine <(echo exit)) 2>&1 >$tmpFile)
            
            mem=${result##*|}
            time=${result%|*}

            #Save to .csv
            echo "$(basename $representation),$instance_size,$time" >> results/$(basename $routine)_benchmark_time.csv
            echo "$(basename $representation),$instance_size,$mem" >> results/$(basename $routine)_benchmark_memory.csv
            
            #Follow up log - after program completion
            cat > $tmpLogFile <<EOF

$(cat $tmpFile)
$normal============================[usr/bin/time]=====================$green
time = $(echo $time) seconds | memory used = $(echo $mem) KBi
Saved to results/$(basename $routine)_benchmark_time.csv results/$(basename $routine)_benchmark_memory.csv

$normal
EOF
        printf "$(more $tmpLogFile)" 

        done
    done
done
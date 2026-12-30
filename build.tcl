# Usage (from the repository root):
#   vivado -mode batch -source scripts/build.tcl -tclargs <top_module>
# Needs: rtl/*.v and constr/*.xdc (from Digilent's Nexys A7-100T master XDC).

set root [file normalize [file join [file dirname [info script]] ..]]
set top  [expr {$argc > 0 ? [lindex $argv 0] : "top"}]
set part xc7a100tcsg324-1

create_project -force fft_fellowship [file join $root vivado] -part $part

set rtl [glob -nocomplain [file join $root rtl *.v]]
set xdc [glob -nocomplain [file join $root constr *.xdc]]
set tb  [glob -nocomplain [file join $root tb *.v]]

if {[llength $rtl] == 0} { puts "ERROR: no Verilog files in rtl/"; exit 1 }
add_files $rtl
if {[llength $xdc] > 0} { add_files -fileset constrs_1 $xdc }
if {[llength $tb]  > 0} { add_files -fileset sim_1 $tb }
set_property top $top [current_fileset]

launch_runs synth_1 -jobs 4
wait_on_run synth_1
if {[get_property PROGRESS [get_runs synth_1]] != "100%"} { puts "ERROR: synthesis failed"; exit 1 }

launch_runs impl_1 -to_step write_bitstream -jobs 4
wait_on_run impl_1
if {[get_property PROGRESS [get_runs impl_1]] != "100%"} { puts "ERROR: implementation failed"; exit 1 }

open_run impl_1
file mkdir [file join $root reports]
report_timing_summary -file [file join $root reports timing_summary.rpt]
report_utilization    -file [file join $root reports utilization.rpt]
report_power          -file [file join $root reports power.rpt]
puts "Build finished. Reports are in reports/"

## Clock Signal (100 MHz onboard oscillator)
set_property PACKAGE_PIN E3 [get_ports clk]
set_property IOSTANDARD LVCMOS33 [get_ports clk]
create_clock -period 10.000 -name clk -waveform {0 5} [get_ports clk]

## Reset Button (SW7)
set_property PACKAGE_PIN N17 [get_ports reset]
set_property IOSTANDARD LVCMOS33 [get_ports reset]

## Emergency Button (SW8)
set_property PACKAGE_PIN U18 [get_ports emergency]
set_property IOSTANDARD LVCMOS33 [get_ports emergency]

## Output LEDs (LD0, LD1)
set_property PACKAGE_PIN V17 [get_ports {signal[0]}]
set_property PACKAGE_PIN U17 [get_ports {signal[1]}]
set_property IOSTANDARD LVCMOS33 [get_ports {signal[*]}]

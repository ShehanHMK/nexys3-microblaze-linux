# Linux-Capable MicroBlaze SoC on Spartan-6

This project demonstrates the design, implementation, and bring-up of a custom Linux-capable MicroBlaze System-on-Chip (SoC) on the Digilent Nexys 3 FPGA development board.

The platform was developed using Xilinx ISE/EDK 14.7, integrating an MMU-enabled MicroBlaze processor, external CellularRAM, AXI-based peripherals, and a lightweight embedded Linux environment.

## System Specifications

- **Development Board:** Digilent Nexys 3
- **FPGA:** Xilinx Spartan-6 XC6SLX16 (-3)
- **Processor:** MicroBlaze v8.50.c
- **System Clock:** 50 MHz
- **Memory:** 16 KiB BRAM and 16 MiB CellularRAM
- **Cache:** 4 KiB instruction and 4 KiB data caches
- **Peripherals:** AXI EMC, UARTLite, Timer and Interrupt Controller
- **Linux Kernel:** Linux 3.15
- **Root Filesystem:** BusyBox-based initramfs
- **Boot Mechanism:** JTAG-based deployment using XMD

## Project Highlights

- Custom MMU-enabled MicroBlaze hardware architecture.
- External memory integration and bare-metal validation.
- Linux kernel configuration and cross-compilation.
- Hardware-specific device tree development.
- BusyBox-based user-space environment.
- FPGA timing closure and assembly-level debugging.
- Successful Linux boot on physical FPGA hardware.

## Future Developments

- Autonomous bootloader implementation.
- Persistent storage integration.
- Processor clock frequency and performance optimisation.
- Custom FPGA peripherals and Linux device drivers.
- Hardware acceleration and hardware–software co-design.



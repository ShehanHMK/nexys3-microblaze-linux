#include "xil_printf.h"
#include "xil_cache.h"

int main(void)
{
    Xil_ICacheDisable();
    Xil_DCacheDisable();

    xil_printf("\r\n");
    xil_printf("Executing from external PSRAM\r\n");
    xil_printf("Uncached instruction test PASS\r\n");

    Xil_ICacheEnable();
    Xil_DCacheEnable();

    xil_printf("Caches enabled\r\n");
    xil_printf("PSRAM execution test PASS\r\n");

    while (1) {
    }

    return 0;
}

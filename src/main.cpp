#include <stdio.h>
#include <fcntl.h>
#include <termios.h>
#include <unistd.h>
// #include <errno.h>

void main(void)
{
	int fd; /*File Descriptor*/
	fd = open("/dev/ttyUSB0", O_RDWR | O_NOCTTY | O_NDELAY);
	if (fd == -1) /* Error Checking */
		printf("\n  Error! in Opening ttyUSB0  ");
	struct termios SerialPortSettings;
	tcgetattr(fd, &SerialPortSettings);
	cfsetispeed(&SerialPortSettings, B115200); // 设置波特率
	cfsetospeed(&SerialPortSettings, B115200);
	SerialPortSettings.c_cflag &= ~PARENB; // 设置没有校验
	SerialPortSettings.c_cflag &= ~CSTOPB; // 停止位 = 1
	SerialPortSettings.c_cflag &= ~CSIZE;
	SerialPortSettings.c_cflag |= CS8; // 设置数据位 = 8
	SerialPortSettings.c_cflag &= ~CRTSCTS;
	SerialPortSettings.c_cflag |= CREAD | CLOCAL;
	SerialPortSettings.c_iflag &= ~(IXON | IXOFF | IXANY);		   // 关闭软件流动控制
	SerialPortSettings.c_iflag &= ~(ICANON | ECHO | ECHOE | ISIG); // 设置操作模式
	SerialPortSettings.c_oflag &= ~OPOST;

	if ((tcsetattr(fd, TCSANOW, &SerialPortSettings)) != 0)
		printf("\n  ERROR ! in Setting attributes");

	char write_buffer[] = "111";// 定义传输内容
	int bytes_written = 0;// 传输字节数

	while (1)
	{
		// 串口写数据
		bytes_written = write(fd, write_buffer, sizeof(write_buffer));
		printf("\n  %s written to ttyUSB0", write_buffer);
	}
	close(fd);
}

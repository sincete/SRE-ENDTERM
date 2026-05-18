provider "aws" {
  region = var.aws_region
}

resource "aws_security_group" "sre_sg" {
  name        = "sre-assignment-sg"
  description = "Allow HTTP, SSH, Grafana and Prometheus"

  dynamic "ingress" {
    for_each = var.allowed_ports
    content {
      from_port   = ingress.value
      to_port     = ingress.value
      protocol    = "tcp"
      cidr_blocks = ["0.0.0.0/0"]
    }
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_instance" "sre_server" {
  ami                    = var.ami_id
  instance_type          = var.instance_type
  vpc_security_group_ids = [aws_security_group.sre_sg.id]

  tags = {
    Name        = "SRE-Assignment-Node"
    Environment = "assignment"
    ManagedBy   = "terraform"
  }
}
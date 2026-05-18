variable "aws_region" {
  description = "AWS region to deploy resources"
  type        = string
  default     = "eu-central-1"
}

variable "instance_type" {
  description = "Type of EC2 instance"
  type        = string
  default     = "t3.micro"
}

variable "allowed_ports" {
  description = "Ports required by assignment"
  type        = list(number)
  default     = [22, 80, 3000, 9090]
}

variable "ami_id" {
  description = "AMI ID for EC2 instance"
  type        = string
}
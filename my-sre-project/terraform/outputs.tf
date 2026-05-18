output "public_ip" {
  description = "The public IP address of the provisioned VM"
  value       = aws_instance.sre_server.public_ip
}
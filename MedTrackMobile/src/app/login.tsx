import {Box , Heading , Text , VStack ,FormControl, FormControlLabel, FormControlLabelText,
Input, InputField , Button , ButtonText , InputSlot , InputIcon , EyeIcon ,MailIcon,
EyeOffIcon
} from "@gluestack-ui/themed";
import { useState } from "react";


export default function LoginScreen(){
    const [email , setEmail]=useState("")
    const [password , setPassword]=useState("")
    const [showPassword , setChangePassword]=useState(false)
    return(
        <Box flex={1} bg="$backgroundLight0" justifyContent="center" px="$6">
          <VStack space="xl" maxWidth={400} w="$full" alignSelf="center">
            <VStack space="md" alignItems="center">
                <Heading size="2xl">Delegue Medical</Heading>
                <Text color="$textLight500">Sign in to continu</Text>
            </VStack>
            <FormControl>
                <FormControlLabel>
                    <FormControlLabelText>Adresse e-mail</FormControlLabelText>
                </FormControlLabel>
            </FormControl>
            <Input
              borderRadius="$xl"
               size="xl"  bg="#F5F7F9" borderColor="#E2E8F0">
                <InputField
                    placeholder="your@example.email"
                    value={email}
                    onChangeText={setEmail}
                    keyboardType="email-address"
                    autoCapitalize="none"
                
                  />
                  <InputSlot pr="$3">
                    <InputIcon as={MailIcon}/>
                  </InputSlot>
            </Input>
            <FormControl>
                <FormControlLabel>
                    <FormControlLabelText>Mot de pass</FormControlLabelText>
                </FormControlLabel>
                <Input 
                 borderRadius="$xl"  size="xl"  bg="#F5F7F9" borderColor="#E2E8F0">
                    <InputField
                    
                     placeholder="mot de passe"
                     value={password}
                     onChangeText={setPassword}
                     type={showPassword?"text":"password"}
                     autoCapitalize="none"
                    
                    
                    />
                    <InputSlot pr="$3" onPress={()=>setChangePassword(!showPassword)}>
                        <InputIcon as={showPassword?EyeIcon:EyeOffIcon} />
                    </InputSlot>
                </Input>
            </FormControl>
            <Button size="lg" >
                <ButtonText>Se connecter</ButtonText>
            </Button>
         </VStack>
        </Box>
    )
}
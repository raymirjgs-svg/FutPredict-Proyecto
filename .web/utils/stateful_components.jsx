import {Select as RadixThemesSelect} from "@radix-ui/themes"
import {StateContexts} from "$/utils/context"
import {Fragment,useContext,useEffect} from "react"
import {jsx} from "@emotion/react"

export function Select__group_a182943e1bd53a89827ab24fb8ddd998 () {
  const reflex___state____state__fut_predict____fut_predict____state = useContext(StateContexts.reflex___state____state__fut_predict____fut_predict____state)



  return (
    jsx(RadixThemesSelect.Group,{},"",reflex___state____state__fut_predict____fut_predict____state.equipos_disponibles_rx_state_.map((item_rx_state_,index_a4c056de887ac0859af139cad1744de9)=>(jsx(RadixThemesSelect.Item,{key:index_a4c056de887ac0859af139cad1744de9,value:item_rx_state_},item_rx_state_))))
  )
}
